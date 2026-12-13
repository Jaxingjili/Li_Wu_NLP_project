"""Build the expansion from reviewed scenario specifications and the local filing extract."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from risk_disclosure import rewrites

ROOT = Path(__file__).resolve().parent
SNAPSHOT = "spgi-ratings-formal-v2"
SOURCE_HASH = "6cf7844d6c4426108627a1fadc0939995651a183075a92d2aa1c3b785f5563eb"
FILINGS = {
    "E07": ("Business and Operational Risks", "18", "the debt issuance plans of certain categories of borrowers",
            "Market conditions can affect issuance plans of particular borrower categories and the Ratings segment.",
            "The specific instruments and events are hypothetical. Item 1 describes the agency's structured-finance and bank-loan rating activities."),
    "E08": ("Competition", "20", "support to locally-based competitors",
            "Government support and official criteria may strengthen local rating agencies.",
            "Explicitly includes locally based rating agencies."),
    "E09": ("Competition", "20", "the basis of a number of factors",
            "Credit-rating markets compete on price, service, geographic coverage and other factors.",
            "Credit ratings are listed among the affected markets. Specific pricing and customer effects are hypothetical."),
    "E10": ("Customer consolidation and spending", "20–21", "The consolidation of customers resulting from mergers",
            "Customer consolidation can shrink the customer base and change purchasing.",
            "Company-wide discussion used for hypothetical rating-service scenarios."),
    "E11": ("International operating risks", "22–23", "including data localization requirements",
            "International operations face licensing, local laws, and restrictions including data localization.",
            "Company-wide discussion used for hypothetical rating-agency requirements."),
    "E12": ("Reputation, credibility and brand", "22", "independence and integrity of our credit ratings",
            "Questions about the independence and integrity of ratings may weaken confidence and harm reputation.",
            "Explicitly includes credit ratings among the affected products."),
    "E13": ("Reputation, credibility and brand", "22", "including, but not limited to, rating actions",
            "Market volatility and hindsight can bring public or regulatory scrutiny to rating actions.",
            "Explicitly mentions rating actions as a type of decision subject to scrutiny."),
    "E14": ("Liability or reputational harm from offerings", "18", "even one in which the outcome is ultimately favorable to us",
            "Defending product claims can consume personnel and money even if the claim resolves favorably.",
            "The surrounding disclosure identifies Ratings as exposed. Individual investigations and claims are hypothetical."),
}
ROLE = "The credit rating agency providing the ratings described."
FIELDS = ("driver", "channel", "outcome", "effect_direction", "modality", "scope", "timing")
SNAPSHOT_FILES = ("sources.jsonl", "fact_cards.jsonl", "passages.jsonl",
                  "evaluation_key.jsonl", "real_excerpt_index.jsonl")
ORDERS = {"D": "driver_first", "I": "impact_first"}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_jsonl(path, rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def build(baseline, archive, root):
    manifest = json.loads((baseline / "manifest.json").read_text())
    for name in SNAPSHOT_FILES:
        if digest(baseline / name) != manifest["files_sha256"][name]:
            raise ValueError(f"Frozen original mismatch in {name}")
    if digest(archive) != SOURCE_HASH:
        raise ValueError("Incorrect filing extract")
    source = archive.read_text()
    old_sources = list(rewrites.read_jsonl(baseline / "sources.jsonl"))
    sources = []
    filing = {key: old_sources[0][key] for key in
              ("issuer", "cik", "accession", "fiscal_year", "section", "filing_url")}
    for evidence, (heading, pages, anchor, mechanism, scope) in FILINGS.items():
        if source.count(anchor) != 1:
            raise ValueError(f"{evidence}: filing anchor is not unique")
        sources.append(dict(filing, evidence_id=evidence, risk_heading=heading, printed_filing_pages=pages,
                            archive_text_anchor=anchor, archive_text_anchor_offset=source.index(anchor),
                            archive_text_sha256=SOURCE_HASH, mechanism_paraphrase=mechanism,
                            attribution_scope=scope))

    cards, passages, answers = [], [], []
    id_number = 17
    theme_counts = Counter()
    known_evidence = {row["evidence_id"] for row in old_sources + sources}
    for line in (ROOT / "scenarios.txt").read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        if line.startswith("@"):
            theme = line[1:]
            continue
        id_number += 1
        scenario = f"RG{id_number:02d}"
        fields = [value.strip() for value in line.split("|")]
        evidence, title, contrast, a, b = fields[:5]
        facts = dict(zip(FIELDS, [value or None for value in fields[5:12]], strict=True))
        templates = dict(zip(ORDERS, fields[12:], strict=True))
        if (contrast not in FIELDS or facts[contrast] is not None or not a or not b or a == b
                or any(sum(1 for _ in re.finditer(r"[{][^{}/]+/[^{}]+[}]", text)) != 1
                       for text in templates.values())):
            raise ValueError(f"{scenario}: invalid contrast or template")
        evidence_ids = evidence.split(",")
        if not set(evidence_ids) <= known_evidence:
            raise ValueError(f"{scenario}: missing evidence")
        theme_counts[theme] += 1

        for index, (side, value) in enumerate(zip("AB", (a, b), strict=True)):
            card_id = f"{scenario}-{side}"
            cards.append(dict(
                scenario_id=scenario, card_id=card_id, theme=theme, scenario_title=title,
                evidence_ids=evidence_ids, contrast_field=contrast, facts={"firm_role": ROLE, **facts, contrast: value},
                provenance="synthetic_scenario_anchored_to_filing",
            ))
            for order_index, (order, template) in enumerate(templates.items()):
                text = re.sub(r"[{]([^{}]+?)/([^{}]+)[}]", lambda match: match[index+1], template)
                passage_id = f"{card_id}-{order}"
                opposite = "I" if order == "D" else "D"
                other_side = "B" if side == "A" else "A"
                match_id = f"{card_id}-{opposite}"
                distractor_id = f"{scenario}-{other_side}-{opposite}"
                candidates = [match_id, distractor_id]
                if (id_number + index + order_index) % 2:
                    candidates.reverse()
                passages.append(dict(passage_id=passage_id, split="test", source_text=text))
                answers.append(dict(
                    passage_id=passage_id, scenario_id=scenario, card_id=card_id, source_order=ORDERS[order],
                    candidate_passage_ids=candidates, correct_match_id=match_id, hard_negative_id=distractor_id,
                ))

    if id_number != 65 or sorted(theme_counts.values()) != [12] * 4:
        raise ValueError(f"Expected 48 new scenarios in four themes, found {theme_counts}")

    def bundle(path, additions_only):
        new_ids = [row["scenario_id"] for row in cards[::2]]
        snapshot = SNAPSHOT + ("-additions" if additions_only else "")
        run = path / "generation"
        run.mkdir(parents=True, exist_ok=True)
        for name, records in zip(SNAPSHOT_FILES, (sources, cards, passages, answers, []), strict=True):
            destination = path / name
            write_jsonl(destination, records)
            if not additions_only or name in {"sources.jsonl", "real_excerpt_index.jsonl"}:
                destination.write_bytes((baseline / name).read_bytes() + destination.read_bytes())
        count = len(passages) + (0 if additions_only else 64)
        write_json(path / "manifest.json", dict(
            snapshot=snapshot, original_snapshot=manifest["snapshot"],
            scenario_ids=([] if additions_only else manifest["scenario_ids"]) + new_ids,
            expansion_scenario_ids=new_ids,
            pilot_excluded=manifest["pilot_excluded"],
            counts=dict(scenarios=count//4, fact_cards=count//2, formal_passages=count,
                        retrieval_queries=count, real_case_study_excerpts=4),
            files_sha256={name: digest(path / name) for name in SNAPSHOT_FILES},
        ))
        requests = rewrites.make_requests(path / "passages.jsonl")
        write_jsonl(run / "requests.jsonl", requests)
        config = json.loads((baseline / "generation/run_config.json").read_text())
        config.update(run_id=snapshot, input_snapshot=snapshot, input_sha256=digest(path / "passages.jsonl"),
                      requests_sha256=digest(run / "requests.jsonl"), counts=dict(Counter(r["condition"] for r in requests)))
        write_json(run / "run_config.json", config)
        return requests

    expanded = bundle(root, False)
    added = bundle(root / "additions", True)
    old_requests = list(rewrites.read_jsonl(baseline / "generation/requests.jsonl"))
    if expanded != old_requests + added or len(expanded) != 768:
        raise ValueError("Expansion changed the original requests")
    print("Built 64 scenarios and 256 passages. Expansion adds 576 requests per model.")
    print("New contrast counts:", Counter(row["contrast_field"] for row in cards[::2]))


if __name__ == "__main__":
    arg = argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--baseline", required=True, type=Path)
    arg.add_argument("--archive", required=True, type=Path)
    arg.add_argument("--output", type=Path, default=ROOT)
    options = arg.parse_args()
    build(options.baseline, options.archive, options.output)
