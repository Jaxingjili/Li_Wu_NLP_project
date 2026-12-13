"""Plot the RG12 example and paired Sentence-BERT ranking changes from saved scores."""

from collections import Counter
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch


FIGURES = Path(__file__).resolve().parent
BENCHMARK = FIGURES.parent
EXAMPLE = "RG12-B-I"
INK = "#172B3A"
MUTED = "#526575"
GRID = "#DCE5EB"
SAME_FACT = "#21725E"
DISTRACTOR = "#81516F"


def sentence_bert_scores(path):
    views = {"Raw": {}, "W1": {}}
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if row["encoder"] == "Sentence-BERT" and row["view"] in views:
                views[row["view"]][row["passage_id"]] = row
    if len(views["Raw"]) != 64 or views["Raw"].keys() != views["W1"].keys():
        raise ValueError(f"Expected 64 matched queries in {path}")
    return views


def plot_example(ax, rows):
    for y, row in enumerate(rows):
        same = row["correct_cosine"]
        other = row["negative_cosine"]
        ax.hlines(y, min(same, other), max(same, other), color="#A9BAC6", linewidth=2.5)
        for value, color, marker in [(same, SAME_FACT, "o"), (other, DISTRACTOR, "D")]:
            ax.scatter(value, y, color=color, marker=marker, s=72, zorder=3)
            ax.annotate(
                f"{value:.3f}", (value, y), xytext=(0, 8), textcoords="offset points",
                ha="center", color=INK, fontsize=10,
            )
    ax.set(
        yticks=range(len(rows)), yticklabels=["Original", "GPT W1", "Qwen W1"],
        xlim=(0.835, 0.939), ylim=(2.52, -0.58), xticks=[0.84, 0.86, 0.88, 0.90, 0.92],
        xlabel="Cosine similarity (higher is closer)",
    )
    handles = [
        Line2D([], [], ls="", marker="o", color=SAME_FACT, label="Same fact"),
        Line2D([], [], ls="", marker="D", color=DISTRACTOR, label="Distractor"),
    ]
    ax.legend(
        handles=handles, ncols=2, frameon=False, loc="lower left",
        bbox_to_anchor=(0, 1.02), borderaxespad=0, fontsize=10,
    )


def plot_ranking_changes(ax, runs):
    categories = [
        ("Worse", DISTRACTOR, "white"),
        ("Unchanged", GRID, INK),
        ("Better", SAME_FACT, "white"),
    ]
    for y, run in enumerate(runs):
        changes = Counter()
        for passage_id, original in run["Raw"].items():
            difference = run["W1"][passage_id]["score"] - original["score"]
            changes["Better" if difference > 0 else "Worse" if difference < 0 else "Unchanged"] += 1
        left = 0
        for category, color, label_color in categories:
            count = changes[category]
            ax.barh(y, count, left=left, height=0.34, color=color)
            if count:
                ax.text(left + count / 2, y, str(count), color=label_color, ha="center", va="center",
                        fontsize=10, fontweight="bold")
            left += count
    ax.set(
        yticks=[0, 1], yticklabels=["GPT W1", "Qwen W1"],
        xlim=(0, 64), ylim=(1.47, -0.47), xticks=[0, 16, 32, 48, 64],
        xlabel="Queries (out of 64)",
    )
    handles = [Patch(facecolor=color, label=category) for category, color, _ in categories]
    ax.legend(
        handles=handles, ncols=3, frameon=False, loc="lower left",
        bbox_to_anchor=(0, 1.02), borderaxespad=0, fontsize=10,
    )


def main():
    gpt = sentence_bert_scores(BENCHMARK / "retrieval/scores.jsonl")
    qwen = sentence_bert_scores(BENCHMARK / "qwen38/retrieval/scores.jsonl")

    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": INK,
        "font.size": 11,
    })
    fig, (example_ax, changes_ax) = plt.subplots(1, 2, figsize=(11, 4.25))
    fig.subplots_adjust(left=0.105, right=0.975, bottom=0.16, top=0.64, wspace=0.38)
    fig.text(0.028, 0.933, "Sentence-BERT rankings after W1", fontsize=20, weight="bold")
    fig.text(
        0.028, 0.856, "The same-fact candidate should have the higher similarity.",
        fontsize=12, color=MUTED,
    )

    plot_example(example_ax, [gpt["Raw"][EXAMPLE], gpt["W1"][EXAMPLE], qwen["W1"][EXAMPLE]])
    plot_ranking_changes(changes_ax, [gpt, qwen])
    for ax, title in [
        (example_ax, "One query on compliance costs"),
        (changes_ax, "Ranking changes from the original"),
    ]:
        ax.set_title(title, loc="left", pad=35, fontsize=13, fontweight="bold", color=INK)
        ax.set_axisbelow(True)
        ax.grid(axis="x", color=GRID, linewidth=0.8)
        ax.tick_params(axis="both", length=0, pad=7)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
    fig.savefig(FIGURES / "sentence-bert-similarity.png", dpi=240, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
