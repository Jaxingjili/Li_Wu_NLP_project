"""Validate the initial ratings judgments and reproduce their summary."""

from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import random
import sys


EVALUATION = Path(__file__).resolve().parent
BENCHMARK = EVALUATION.parent
SEED = 20261211
CONDITIONS = ("W0", "W1", "H")
ORDERS = ("driver_first", "impact_first")
REFERENCE = "A two-day outage at our distribution center could delay customer shipments."


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def key(row):
    return row["passage_id"], row["condition"]


def counts(rows):
    return {
        "total": len(rows),
        "fidelity_passed": sum(row["fidelity_passed"] for row in rows),
        "order_passed": sum(row["order_passed"] for row in rows),
        "both_passed": sum(row["both_passed"] for row in rows),
    }


def summarize():
    annotations_path = EVALUATION / "annotations.jsonl"
    results_path = BENCHMARK / "generation/results.jsonl"
    config = json.loads((BENCHMARK / "generation/run_config.json").read_text(encoding="utf-8"))
    gold = {row["passage_id"]: row for row in read_rows(BENCHMARK / "evaluation_key.jsonl")}
    cards = read_rows(BENCHMARK / "fact_cards.jsonl")
    results = read_rows(results_path)
    annotations = read_rows(annotations_path)
    require(len(results) == len(annotations) == 192 and len(gold) == 64, "Wrong number of results or inputs")
    require(len({key(row) for row in results}) == 192, "Repeated result keys")
    require({key(row) for row in results} == {(passage, condition) for passage in gold for condition in CONDITIONS},
            "Result keys do not cover all input and condition pairs")

    rng = random.Random(SEED)
    rng.shuffle(results)
    by_condition = {condition: [] for condition in CONDITIONS}
    result_by_key = {key(row): row for row in results}
    fidelity_by_key = {}
    for index, (result, annotation) in enumerate(zip(results, annotations), 1):
        blind_id = f"S{index:03d}"
        require(annotation["blind_id"] == blind_id and key(annotation) == key(result),
                f"{blind_id}: annotation does not match the documented shuffle")
        passage, condition = key(annotation)
        require(annotation["request_sha256"] == result["request_sha256"], f"{blind_id}: mismatched request hash")
        expected_order = gold[passage]["source_order"] if condition == "H" else "driver_first"
        require(annotation["expected_order"] == expected_order, f"{blind_id}: wrong order target")
        require(annotation["observed_order"] in {*ORDERS, "unclear"}, f"{blind_id}: invalid observed order")
        require(isinstance(annotation["issues"], list) and annotation["decision"].strip()
                and annotation["observed_claims"].strip(), f"{blind_id}: missing evidence")
        order = annotation["observed_order"] == expected_order
        fidelity = not annotation["issues"]
        actual = tuple(annotation[field] for field in ("fidelity_passed", "order_passed", "both_passed"))
        require(all(type(value) is bool for value in actual) and actual == (fidelity, order, fidelity and order),
                f"{blind_id}: scores do not match recorded decisions")
        by_condition[condition].append(annotation)
        fidelity_by_key[(passage, condition)] = fidelity

    pair_names = {(True, True): "both_pass", (True, False): "w0_only", (False, True): "w1_only",
                  (False, False): "both_fail"}
    paired = Counter(pair_names[(fidelity_by_key[(passage, "W0")], fidelity_by_key[(passage, "W1")])]
                     for passage in gold)
    themes = sorted({row["theme"] for row in cards})
    review_groups = sorted(rng.choice(sorted({row["scenario_id"] for row in cards if row["theme"] == theme}))
                           for theme in themes)
    review_rows = [row["blind_id"] for row in annotations if gold[row["passage_id"]]["scenario_id"] in review_groups]
    with (EVALUATION / "author_review/scores.csv").open(encoding="utf-8", newline="") as stream:
        template_ids = [row["blind_id"] for row in csv.DictReader(stream)]
    require(len(review_rows) == 48 and review_rows == template_ids, "Author review must include four complete groups")

    h_rows = by_condition["H"]
    return {
        "run_id": config["run_id"],
        "status": "initial_codex_review",
        "reviewer_count": 1,
        "shuffle_seed": SEED,
        "source_results_sha256": hashlib.sha256(results_path.read_bytes()).hexdigest(),
        "annotations_sha256": hashlib.sha256(annotations_path.read_bytes()).hexdigest(),
        "by_condition": {condition: counts(rows) for condition, rows in by_condition.items()},
        "paired_w0_w1_fidelity": dict(sorted(paired.items())),
        "issues_by_condition": {
            condition: dict(sorted(Counter(issue for row in rows for issue in row["issues"]).items()))
            for condition, rows in by_condition.items()
        },
        "h_by_source_order": {
            order: counts([row for row in h_rows if row["expected_order"] == order]) for order in ORDERS
        },
        "h_verbatim_reference": sum(result_by_key[key(row)]["generated_text"] == REFERENCE for row in h_rows),
        "author_review": {"status": "pending", "scenarios": review_groups, "outputs_per_author": len(review_rows)},
    }


if __name__ == "__main__":
    try:
        print(json.dumps(summarize(), indent=2))
    except (KeyError, OSError, ValueError) as error:
        sys.exit(f"Evaluation verification failed: {error}")
