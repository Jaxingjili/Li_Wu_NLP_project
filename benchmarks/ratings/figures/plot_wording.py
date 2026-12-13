"""Plot passage counts for selected phrases in the originals and W1 rewrites."""

import json
from pathlib import Path
import re

import matplotlib

matplotlib.use("Agg")

from matplotlib import pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator


FIGURES = Path(__file__).resolve().parent
RATINGS = FIGURES.parent
PHRASES = (
    "the risk of",
    "the primary risk driver",
    "due to",
    "resulting in",
    "may",
    "is expected",
)
RUNS = (
    ("Original", "#627687", "o", 0.27),
    ("GPT-4.1 mini W1", "#266A9B", "s", 0),
    ("Qwen3.8-27B W1", "#AB6026", "D", -0.27),
)
INK = "#172B3A"
MUTED = "#526575"
GRID = "#DCE5EB"


def read_jsonl(path):
    with path.open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def load_texts():
    originals = {
        row["passage_id"]: row["source_text"]
        for row in read_jsonl(RATINGS / "passages.jsonl")
    }
    corpora = [originals]
    for path in ("generation/results.jsonl", "qwen38/generation/results.jsonl"):
        rows = [row for row in read_jsonl(RATINGS / path) if row["condition"] == "W1"]
        rewrites = {row["passage_id"]: row["generated_text"] for row in rows}
        if len(rows) != len(rewrites) or rewrites.keys() != originals.keys():
            raise ValueError(f"{path} must have one W1 rewrite per original passage.")
        corpora.append(rewrites)
    return corpora


def count_phrases(passages):
    counts = []
    for phrase in PHRASES:
        phrase_pattern = r"\s+".join(re.escape(word) for word in phrase.split())
        pattern = re.compile(rf"\b{phrase_pattern}\b", re.IGNORECASE)
        counts.append(sum(bool(pattern.search(passage)) for passage in passages))
    return counts


def main():
    corpora = load_texts()
    count_by_corpus = [count_phrases(corpus.values()) for corpus in corpora]
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK})
    figure, axes = plt.subplots(figsize=(8.8, 5.4), facecolor="white")
    figure.subplots_adjust(left=0.27, right=0.96, bottom=0.15, top=0.81)
    figure.text(
        0.045, 0.956, "Wording in the original text and W1 rewrites",
        fontsize=17, fontweight="bold", va="top",
    )

    rows = list(reversed(range(len(PHRASES))))
    handles = []
    for (label, color, marker, offset), counts in zip(RUNS, count_by_corpus):
        positions = [row + offset for row in rows]
        axes.scatter(counts, positions, s=45, marker=marker, color=color, zorder=3)
        for count, position in zip(counts, positions):
            axes.annotate(
                str(count), (count, position), xytext=(7, 0), textcoords="offset points",
                va="center", fontsize=9, color=INK,
            )
        handles.append(
            Line2D([], [], color=color, marker=marker, linestyle="none",
                   markersize=6.5, label=label)
        )

    figure.legend(
        handles=handles, loc="upper left", bbox_to_anchor=(0.045, 0.895),
        borderaxespad=0, ncol=3, frameon=False, fontsize=10,
        handlelength=1.05, columnspacing=2.2,
    )
    axes.set_yticks(rows, labels=[f"“{phrase}”" for phrase in PHRASES])
    axes.tick_params(axis="y", length=0, pad=11, labelsize=11, labelcolor=INK)
    axes.tick_params(axis="x", length=0, pad=8, labelsize=10, labelcolor=MUTED)
    axes.set_ylim(-0.61, len(PHRASES) - 0.39)
    max_count = max(max(counts) for counts in count_by_corpus)
    axes.set_xlim(-0.5, max_count + 3)
    axes.set_xlabel(f"Passages containing the phrase (out of {len(corpora[0])})",
                    fontsize=11, color=MUTED, labelpad=12)
    axes.xaxis.set_major_locator(MultipleLocator(5))
    axes.set_axisbelow(True)
    axes.grid(axis="x", color=GRID, linewidth=0.8)
    for spine in axes.spines.values():
        spine.set_visible(False)

    figure.savefig(FIGURES / "wording.png", dpi=240)
    plt.close(figure)


if __name__ == "__main__":
    main()
