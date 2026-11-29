from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd

CHART_DIR = Path(__file__).absolute().parent
JEV_DIR = CHART_DIR.parent
RESULTS_PATH = JEV_DIR / "jev_results.csv"
OUTPUT_PATH = CHART_DIR / "jev_complaint_reasons.png"

ORANGE = "#EA580C"
BLUE = "#2563EB"
PURPLE = "#7C3AED"
GRAY = "#94A3B8"
TEXT = "#1E293B"
SUBTEXT = "#475569"
SLATE = "#64748B"


def main():
    df = pd.read_csv(RESULTS_PATH)
    valid = df[df["complaint_reason"].notna()]

    order = ["delivery", "product", "both", "other_unclear"]
    legend_labels = {
        "delivery": "Delivery issue",
        "product": "Product issue",
        "both": "Both (delivery + product)",
        "other_unclear": "Other / unclear",
    }
    colors = {
        "delivery": ORANGE,
        "product": BLUE,
        "both": PURPLE,
        "other_unclear": GRAY,
    }

    groups = [
        ("At or after delivery", valid[~valid["before_delivery"]]),
        ("Before delivery", valid[valid["before_delivery"]]),
        ("All late reviews", valid),
    ]

    fig, ax = plt.subplots(figsize=(11.5, 5.4))
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    fig.subplots_adjust(left=0.20, right=0.95, top=0.73, bottom=0.18)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.grid(axis="x", color="#E2E8F0", linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)

    y_pos = np.arange(len(groups))
    y_labels = []
    bar_height = 0.52

    for y, (name, sub) in enumerate(groups):
        n_total = len(sub)
        y_labels.append(f"{name}\n(n={n_total:,})")
        counts = sub["complaint_reason"].value_counts().reindex(order, fill_value=0)
        shares = counts / n_total * 100.0

        left = 0.0
        small_notes = []
        for key in order:
            pct = shares[key]
            cnt = int(counts[key])
            label = legend_labels[key] if y == 0 else None
            ax.barh(y, pct, left=left, height=bar_height, color=colors[key],
                    edgecolor="#FFFFFF", linewidth=1.0, zorder=3, label=label)

            if pct >= 9.0:
                text_color = "#FFFFFF" if key != "other_unclear" else "#0F172A"
                ax.text(left + pct / 2, y, f"{pct:.1f}%\n({cnt:,})",
                        ha="center", va="center", fontsize=9.2, fontweight="bold",
                        color=text_color, zorder=4)
            else:
                short = {"product": "Product", "both": "Both", "other_unclear": "Other", "delivery": "Delivery"}[key]
                small_notes.append(f"{short}: {pct:.1f}% ({cnt})")
            left += pct

        if small_notes:
            note_text = "  ·  ".join(small_notes)
            ax.text(100.0, y - bar_height / 2 - 0.10, note_text,
                    ha="right", va="top", fontsize=8.2, color=SUBTEXT)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(y_labels, fontsize=10, fontweight="bold", color=TEXT)
    ax.set_xlabel("Share of reviews (%)", fontsize=10, color=TEXT)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.62, 2.55)
    ax.xaxis.set_major_formatter(mticker.PercentFormatter(decimals=0))
    ax.tick_params(axis="x", colors=TEXT)
    ax.tick_params(axis="y", length=0)

    ax.legend(loc="upper center", bbox_to_anchor=(0.48, 1.15), ncol=4,
              frameon=False, fontsize=9.5)

    total_cost = df["cost_usd"].sum()
    errors = int(df["error"].notna().sum())
    mean_conf = valid["confidence"].mean()

    fig.text(0.04, 0.96, "Why Late Orders Get 1–2 Star Reviews: Delivery Before Arrival, Product After",
             fontsize=13.5, fontweight="bold", ha="left", va="top", color="#0F172A")
    fig.text(0.04, 0.90,
             "Each bar totals 100% of classified low-score reviews with text across the 4 complaint categories",
             fontsize=10, ha="left", va="top", color=SUBTEXT)
    fig.text(0.04, 0.02,
             f"Classified with typesafe/jev-1.13 ({len(valid):,} / {len(df):,} valid, {errors} errors, "
             f"mean confidence {mean_conf:.3f}, total cost ${total_cost:.5f}). Main period: Jan 2017 – Aug 2018.",
             fontsize=8.5, ha="left", va="bottom", color=SLATE)

    fig.savefig(OUTPUT_PATH, dpi=200, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)
    print(f"Saved {OUTPUT_PATH.name}: {len(valid):,} reviews, cost ${total_cost:.5f}, errors {errors}")


if __name__ == "__main__":
    main()
