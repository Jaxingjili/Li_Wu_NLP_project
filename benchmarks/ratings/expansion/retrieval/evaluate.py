"""Evaluate paired same-fact retrieval for the frozen S&P Ratings benchmark."""

import argparse
from collections import Counter, defaultdict
import hashlib
from importlib.metadata import version
import json
from math import isclose
from pathlib import Path
import random


BENCHMARK = Path(__file__).resolve().parent.parent
MODEL_ID = "sentence-transformers/all-mpnet-base-v2"
MODEL_REVISION = "e8c3b32edf5434bc2275fc9bab85f82640a19130"
VIEWS = ("Raw", "W0", "W1")
TIE_TOLERANCE = 1e-12
BOOTSTRAP_DRAWS = 2_000
BOOTSTRAP_SEED = 20261211


def read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_benchmark(root):
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    generation = json.loads((root / "generation/run_summary.json").read_text(encoding="utf-8"))
    files = {"passages.jsonl": manifest["files_sha256"]["passages.jsonl"],
             "evaluation_key.jsonl": manifest["files_sha256"]["evaluation_key.jsonl"],
             "generation/results.jsonl": generation["results_sha256"]}
    for name, expected in files.items():
        if checksum(root / name) != expected:
            raise ValueError(f"{name} differs from the frozen snapshot.")

    inputs = read_jsonl(root / "passages.jsonl")
    raw = {row["passage_id"]: row["source_text"] for row in inputs}
    answers = read_jsonl(root / "evaluation_key.jsonl")
    gold = {row["passage_id"]: row for row in answers}
    count = manifest["counts"]["formal_passages"]
    if not (len(inputs) == len(answers) == len(raw) == len(gold) == count) or raw.keys() != gold.keys():
        raise ValueError("Missing or duplicate source passages or retrieval answers.")
    scenario_sizes = Counter(row["scenario_id"] for row in answers)
    if set(scenario_sizes) != set(manifest["scenario_ids"]) or set(scenario_sizes.values()) != {4}:
        raise ValueError("Expected four queries per frozen scenario.")

    for row in answers:
        candidates = row["candidate_passage_ids"]
        correct = gold[row["correct_match_id"]]
        negative = gold[row["hard_negative_id"]]
        if (len(candidates) != 2 or set(candidates) != {correct["passage_id"], negative["passage_id"]}
                or row["scenario_id"] != correct["scenario_id"] or row["scenario_id"] != negative["scenario_id"]
                or row["card_id"] != correct["card_id"] or row["card_id"] == negative["card_id"]
                or not (row["source_order"] != correct["source_order"] == negative["source_order"])):
            raise ValueError(f"{row['passage_id']}: invalid correct match or hard negative.")

    generated = read_jsonl(root / "generation/results.jsonl")
    views = {"Raw": raw, "W0": {}, "W1": {}}
    keys = {(row["passage_id"], row["condition"]) for row in generated}
    if len(generated) != 3 * count or keys != {(p, c) for p in raw for c in ("W0", "W1", "H")}:
        raise ValueError("Expected one output for every passage and generation condition.")
    for row in generated:
        condition = row["condition"]
        if condition in ("W0", "W1"):
            if row["status"] != "ok" or not row["generated_text"].strip():
                raise ValueError(f"{row['passage_id']} {condition}: missing rewrite.")
            views[condition][row["passage_id"]] = row["generated_text"]
    return views, answers, files


def score_queries(matrix, positions, answers):
    rows = []
    for answer in answers:
        query = answer["passage_id"]
        correct, negative = answer["correct_match_id"], answer["hard_negative_id"]
        same = float(matrix[positions[query]][positions[correct]])
        other = float(matrix[positions[query]][positions[negative]])
        if isclose(same, other, rel_tol=0, abs_tol=TIE_TOLERANCE):
            points, preferred = 0.5, None
        elif same > other:
            points, preferred = 1.0, correct
        else:
            points, preferred = 0.0, negative
        rows.append({
            "passage_id": query,
            "scenario_id": answer["scenario_id"],
            "candidate_passage_ids": answer["candidate_passage_ids"],
            "correct_match_id": correct,
            "hard_negative_id": negative,
            "correct_cosine": same,
            "negative_cosine": other,
            "preferred_passage_id": preferred,
            "score": points,
        })
    return rows


def verify_scoring_example():
    """Check the labels and half credit with the distractor listed first."""
    gold = [{"passage_id": "query", "scenario_id": "example",
             "candidate_passage_ids": ["different", "same"],
             "correct_match_id": "same", "hard_negative_id": "different"}]
    positions = {"query": 0, "same": 1, "different": 2}
    examples = ((0.9, 0.2, 1.0, "same"), (0.2, 0.9, 0.0, "different"), (0.5, 0.5, 0.5, None))
    for same, different, expected, preferred in examples:
        row, = score_queries([[1.0, same, different]], positions, gold)
        if row["score"] != expected or row["preferred_passage_id"] != preferred:
            raise RuntimeError("Hand-check example failed for known correct, incorrect or tied candidates.")


def encode_views(views, ordered_ids, model_cache, local_files_only):
    import numpy as np
    from sentence_transformers import SentenceTransformer
    from sklearn.feature_extraction.text import TfidfVectorizer
    import torch

    ordered_texts = {view: [views[view][passage] for passage in ordered_ids] for view in VIEWS}
    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    vectorizer.fit(ordered_texts["Raw"])
    lexical = {}
    for view, texts in ordered_texts.items():
        vectors = vectorizer.transform(texts)
        lexical[view] = (vectors @ vectors.T).toarray()

    torch.set_num_threads(4)
    model = SentenceTransformer(
        MODEL_ID,
        revision=MODEL_REVISION,
        cache_folder=str(model_cache) if model_cache is not None else None,
        device="cpu",
        local_files_only=local_files_only,
        model_kwargs={"use_safetensors": True},
    )
    dense = {}
    for view, texts in ordered_texts.items():
        vectors = model.encode(texts, normalize_embeddings=True, show_progress_bar=False).astype("float64")
        norms = np.linalg.norm(vectors, axis=1, keepdims=True)
        if not np.isfinite(vectors).all() or not (norms > 0).all():
            raise ValueError(f"{view}: non-finite or zero sentence embedding.")
        vectors /= norms
        dense[view] = np.einsum("id,jd->ij", vectors, vectors, optimize=False)
    return {"TF-IDF": lexical, "Sentence-BERT": dense}


def summarize(views):
    import numpy as np

    per_view = {}
    for view, rows in views.items():
        scores = Counter(row["score"] for row in rows)
        points = sum(row["score"] for row in rows)
        per_view[view] = {"queries": len(rows), "wins": scores[1.0], "ties": scores[0.5],
                          "misses": scores[0.0], "points": points, "accuracy": points / len(rows)}

    by_passage = {row["passage_id"]: row["score"] for row in views["Raw"]}
    by_scenario = defaultdict(list)
    changes = Counter()
    for row in views["W1"]:
        delta = row["score"] - by_passage[row["passage_id"]]
        by_scenario[row["scenario_id"]].append(delta)
        changes["improved" if delta > 0 else "worsened" if delta < 0 else "unchanged"] += 1
    group_means = [sum(values) / len(values) for _, values in sorted(by_scenario.items())]
    rng = random.Random(BOOTSTRAP_SEED)
    draws = [sum(rng.choices(group_means, k=len(group_means))) / len(group_means)
             for _ in range(BOOTSTRAP_DRAWS)]
    paired = {
        "difference": per_view["W1"]["accuracy"] - per_view["Raw"]["accuracy"],
        "bootstrap_percentile_ci_95": [float(value) for value in np.quantile(draws, [0.025, 0.975])],
        "query_scores_improved": changes["improved"],
        "query_scores_worsened": changes["worsened"],
        "query_scores_unchanged": changes["unchanged"],
    }
    return {"views": per_view, "paired_w1_minus_raw": paired}


def evaluate(args):
    views, answers, hashes = load_benchmark(args.benchmark)
    ids = list(views["Raw"])
    positions = {passage: idx for idx, passage in enumerate(ids)}
    similarities = encode_views(views, ids, args.cache_dir, args.local_files_only)
    manifest = json.loads((args.benchmark / "manifest.json").read_text(encoding="utf-8"))
    expansion = set(manifest.get("expansion_scenario_ids", []))
    summaries, records = {}, []
    for encoder, matrices in similarities.items():
        scores = {view: score_queries(matrix, positions, answers) for view, matrix in matrices.items()}
        summaries[encoder] = summarize(scores)
        if expansion and expansion < set(manifest["scenario_ids"]):
            summaries[encoder]["scenario_groups"] = {
                group: summarize({view: [row for row in rows if (row["scenario_id"] in expansion) == included]
                                  for view, rows in scores.items()})
                for group, included in (("original", False), ("expansion", True))
            }
        records.extend({"encoder": encoder, "view": view, **row} for view, rows in scores.items() for row in rows)

    args.output.mkdir(parents=True, exist_ok=True)
    scores_path = args.output / "scores.jsonl"
    with scores_path.open("w", encoding="utf-8") as stream:
        for row in records:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    summary = {
        "benchmark_files_sha256": hashes,
        "scores_sha256": checksum(scores_path),
        "model": {"id": MODEL_ID, "revision": MODEL_REVISION, "device": "cpu"},
        "packages": {name: version(name) for name in
                     ("numpy", "scikit-learn", "torch", "sentence-transformers", "transformers")},
        "tfidf": {"fit_view": "Raw", "word_ngram_range": [1, 2]},
        "tie_absolute_tolerance": TIE_TOLERANCE,
        "bootstrap": {"unit": "scenario", "draws": BOOTSTRAP_DRAWS, "seed": BOOTSTRAP_SEED},
        "encoders": summaries,
    }
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(records)} scored queries across two encoders and three views.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark", type=Path, default=BENCHMARK)
    parser.add_argument("--output", type=Path, help="Directory for scores and summary")
    parser.add_argument("--cache-dir", type=Path, help="Optional Hugging Face model cache")
    parser.add_argument("--local-files-only", action="store_true")
    parser.add_argument("--verify-example", action="store_true", help="Check the scoring example without loading models")
    args = parser.parse_args()
    verify_scoring_example()
    print("Verified the same-card match, the distractor, and 0.5 points for a tie.", flush=True)
    if args.verify_example:
        return
    if args.output is None:
        parser.error("retrieval requires --output")
    evaluate(args)


if __name__ == "__main__":
    main()
