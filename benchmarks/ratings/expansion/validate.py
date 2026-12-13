"""Validate the frozen S&P Ratings benchmark and optional Item 1A extracts."""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SCENARIOS = {f"RG{number:02d}" for number in range(2, 66)}
THEMES = {
    "Debt issuance and rating volume",
    "Rating demand and client loss",
    "Regulation and compliance",
    "Litigation and reputation",
}
SNAPSHOT_FILES = {
    "passages.jsonl",
    "fact_cards.jsonl",
    "evaluation_key.jsonl",
    "sources.jsonl",
    "real_excerpt_index.jsonl",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def indexed_rows(filename, key):
    rows = {}
    for line in (ROOT / filename).read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        identifier = row[key]
        require(identifier not in rows, f"{filename}: duplicate {identifier}")
        rows[identifier] = row
    return rows


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_excerpts(item_1a_dir, sources, excerpts):
    for rows, hash_field in ((sources, "archive_text_sha256"), (excerpts, "item_1a_extract_sha256")):
        first = next(iter(rows.values()))
        extract_path = item_1a_dir / str(first["fiscal_year"]) / f"{first['accession']}.txt"
        data = extract_path.read_bytes()
        checksum = digest(data)
        text = data.decode("utf-8")
        for identifier, row in rows.items():
            require(checksum == row[hash_field], f"{identifier}: archive extract hash mismatch")
            if hash_field == "archive_text_sha256":
                anchor, start = row["archive_text_anchor"], row["archive_text_anchor_offset"]
                require(text.count(anchor) == 1 and text.find(anchor) == start, f"{identifier}: anchor mismatch")
            else:
                start, end = row["item_1a_char_start"], row["item_1a_char_end_exclusive"]
                excerpt = text[start:end].encode("utf-8")
                require(digest(excerpt) == row["excerpt_sha256"], f"{identifier}: excerpt mismatch")


def validate(item_1a_dir):
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    require(set(manifest["scenario_ids"]) == SCENARIOS, "Unexpected scenario list")
    require(manifest["expansion_scenario_ids"] == [f"RG{i:02d}" for i in range(18, 66)], "Unexpected expansion list")
    frozen_hashes = manifest["files_sha256"]
    require(set(frozen_hashes) == SNAPSHOT_FILES, "Unexpected snapshot file list")
    for name, expected in frozen_hashes.items():
        require(digest((ROOT / name).read_bytes()) == expected, f"{name}: snapshot hash mismatch")

    passages = indexed_rows("passages.jsonl", "passage_id")
    answers = indexed_rows("evaluation_key.jsonl", "passage_id")
    cards = indexed_rows("fact_cards.jsonl", "card_id")
    sources = indexed_rows("sources.jsonl", "evidence_id")
    excerpts = indexed_rows("real_excerpt_index.jsonl", "passage_id")
    expected_cards = {f"{scenario}-{side}" for scenario in SCENARIOS for side in ("A", "B")}
    require(set(cards) == expected_cards, "Expected exactly two cards per formal scenario")
    expected_passages = {f"{card}-{order}" for card in expected_cards for order in ("D", "I")}
    require(set(passages) == set(answers) == expected_passages, "Expected 256 passages with matching answer rows")
    texts = [row["source_text"] for row in passages.values()]
    require(len(set(texts)) == 256 and all(text.strip() for text in texts), "Empty or duplicate passage text")
    require(all(row["split"] == "test" for row in passages.values()), "Expected only formal test passages")
    require(len(sources) == 14 and len(excerpts) == 4, "Expected 14 anchors and four real excerpts")

    themes = Counter()
    for scenario in SCENARIOS:
        left, right = (cards[f"{scenario}-{side}"] for side in ("A", "B"))
        for field in ("scenario_id", "contrast_field", "theme", "evidence_ids"):
            require(left[field] == right[field], f"{scenario}: card metadata differs in {field}")
        require(left["scenario_id"] == scenario, f"{scenario}: wrong card scenario")
        require(left["evidence_ids"] and set(left["evidence_ids"]) <= sources.keys(), f"{scenario}: missing source")
        themes[left["theme"]] += 1
        facts_a, facts_b = left["facts"], right["facts"]
        require(facts_a.keys() == facts_b.keys(), f"{scenario}: fact fields differ")
        differences = {field for field in facts_a if facts_a[field] != facts_b[field]}
        require(differences == {left["contrast_field"]}, f"{scenario}: unexpected fact changes {differences}")
    require(themes == Counter(dict.fromkeys(THEMES, 16)), "Expected 16 scenarios per theme")

    positions = Counter()
    for passage_id, row in answers.items():
        scenario, side, order = passage_id.split("-")
        expected_order = "driver_first" if order == "D" else "impact_first"
        require(row["source_order"] == expected_order, f"{passage_id}: wrong order label")
        require(row["scenario_id"] == scenario and row["card_id"] == f"{scenario}-{side}",
                f"{passage_id}: wrong card or scenario")
        opposite_order = "I" if order == "D" else "D"
        other_side = "B" if side == "A" else "A"
        match = f"{scenario}-{side}-{opposite_order}"
        other = f"{scenario}-{other_side}-{opposite_order}"
        require(row["correct_match_id"] == match and row["hard_negative_id"] == other,
                f"{passage_id}: wrong correct match or distractor")
        candidates = row["candidate_passage_ids"]
        require(len(candidates) == 2 and set(candidates) == {match, other}, f"{passage_id}: wrong candidates")
        positions[candidates.index(match)] += 1
    require(positions == {0: 128, 1: 128}, "Correct candidate positions are imbalanced")

    print("Verified snapshot hashes, 64 scenarios, 128 cards, and all 256 input and retrieval pairs.")
    if item_1a_dir is not None:
        check_excerpts(item_1a_dir, sources, excerpts)
        print("Verified 14 FY2024 anchors and exact source boundaries for four FY2022 excerpts.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--item-1a-dir", type=Path, help="Optional directory with YEAR/ACCESSION.txt extracts")
    try:
        validate(parser.parse_args().item_1a_dir)
    except (KeyError, OSError, ValueError) as error:
        parser.exit(1, f"Validation failed: {error}\n")
