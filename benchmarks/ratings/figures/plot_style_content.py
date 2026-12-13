"""Plot observed opening order and factual fidelity for the formal rewrites."""

from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch


FIGURES = Path(__file__).resolve().parent
BENCHMARK = FIGURES.parent
INK = "#172B3A"
MUTED = "#526575"
GRID = "#DCE5EB"
IMPACT = "#E7EDF1"
UNCLEAR = "#778491"
ORIGINAL = "#627687"
GPT = "#266A9B"
QWEN = "#AB6026"


@dataclass(frozen=True)
class Row:
    label: str
    color: str
    openings: Counter
    faithful: int | None = None


def read_jsonl(path):
    with path.open(encoding="utf-8") as records:
        return [json.loads(record) for record in records if record.strip()]


def summarized_rows():
    sources = read_jsonl(BENCHMARK / "evaluation_key.jsonl")
    source_ids = {row["passage_id"] for row in sources}
    if len(sources) != 64 or len(source_ids) != len(sources):
        raise ValueError("Expected 64 distinct source passages.")
    rows = [Row("Original", ORIGINAL, Counter(row["source_order"] for row in sources))]
    models = [
        ("GPT-4.1 mini", GPT, BENCHMARK / "evaluation" / "annotations.jsonl"),
        ("Qwen3.8-27B", QWEN, BENCHMARK / "qwen38" / "evaluation" / "annotations.jsonl"),
    ]
    for model, color, annotations in models:
        reviewed = read_jsonl(annotations)
        for condition in ("W0", "W1"):
            selected = [row for row in reviewed if row["condition"] == condition]
            if len(selected) != len(sources) or {row["passage_id"] for row in selected} != source_ids:
                raise ValueError(f"{model} {condition} requires one judgment per source passage.")
            openings = Counter(row["observed_order"] for row in selected)
            if set(openings) - {"driver_first", "impact_first", "unclear"}:
                raise ValueError(f"{model} {condition} has an unexpected opening order label.")
            faithful = sum(row["fidelity_passed"] for row in selected)
            rows.append(Row(f"{model}  {condition}", color, openings, faithful))
    return len(sources), rows


def bar_segment(ax, y, start, count, fill, label_color):
    ax.barh(y, count, left=start, height=0.64, color=fill, zorder=2)
    if count >= 8:
        ax.text(start + count / 2, y, str(count), ha="center", va="center",
                color=label_color, fontsize=10, fontweight="bold", zorder=3)


def draw_figure():
    passages, rows = summarized_rows()
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.color": INK, "font.size": 10})
    fig, (opening, fidelity) = plt.subplots(1, 2, figsize=(10.8, 4.55), facecolor="white")
    fig.subplots_adjust(left=0.185, right=0.96, bottom=0.235, top=0.73, wspace=0.18)
    fig.text(0.035, 0.93, "Opening order and facts preserved", fontweight="bold", fontsize=19)
    fig.text(0.035, 0.868, "64 passages per row. W0 and W1 both target a driver-first opening.",
             color=MUTED, fontsize=10.5)

    positions = (4.2, 3.04, 2.09, 0.95, 0)
    ticks = range(0, passages + 1, 16)
    for ax, title in zip((opening, fidelity), ("A   First substantive clause", "B   Factual fidelity")):
        ax.set_title(title, loc="left", color=INK, fontsize=13, fontweight="bold", pad=12)
        ax.set(xlim=(0, passages), ylim=(-0.5, 4.65), xticks=ticks, yticks=positions)
        ax.grid(axis="x", color=GRID, linewidth=0.75)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both", length=0)
        ax.tick_params(axis="x", pad=7, labelsize=9, labelcolor=MUTED)
        for spine in ax.spines.values():
            spine.set_visible(False)

    for y, row in zip(positions, rows):
        driver = row.openings["driver_first"]
        impact = row.openings["impact_first"]
        bar_segment(opening, y, 0, driver, row.color, "white")
        bar_segment(opening, y, driver, impact, IMPACT, INK)
        unclear = row.openings["unclear"]
        if unclear:
            bar_segment(opening, y, driver + impact, unclear, UNCLEAR, "white")
        if row.faithful is not None:
            bar_segment(fidelity, y, 0, row.faithful, row.color, "white")
            bar_segment(fidelity, y, row.faithful, passages - row.faithful, IMPACT, INK)

    opening.set_yticklabels([row.label for row in rows], color=INK, fontweight="medium")
    opening.tick_params(axis="y", pad=9)
    fidelity.tick_params(axis="y", labelleft=False)
    fidelity.text(2, positions[0], "Original passages serve as the reference",
                  va="center", color=MUTED, fontsize=9)
    legend_style = {"loc": "upper left", "bbox_to_anchor": (-0.015, -0.15), "frameon": False,
                    "handlelength": 1.2, "handleheight": 0.9, "columnspacing": 1.1, "fontsize": 9}
    opening.legend(handles=[
        Patch(facecolor=ORIGINAL, label="Driver first"),
        Patch(facecolor=IMPACT, label="Impact first"),
        Patch(facecolor=UNCLEAR, label="Unclear (1)"),
    ], ncols=3, **legend_style)
    fidelity.legend(handles=[
        Patch(facecolor=ORIGINAL, label="Facts preserved"),
        Patch(facecolor=IMPACT, label="Fidelity failed"),
    ], ncols=2, **legend_style)
    fig.text(0.035, 0.045, "Rewrite judgments are from the initial Codex review.",
             color=MUTED, fontsize=9)
    fig.savefig(FIGURES / "style-content.png", dpi=240, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    draw_figure()
