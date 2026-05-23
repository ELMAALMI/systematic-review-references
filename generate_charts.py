"""
generate_charts.py
==================
MDRE SLR 2015-2025 — Visualisation Script
Generates all figures used in the PRISMA-compliant systematic literature review:

  "Model-Driven Reverse Engineering for Software Migration and Modernization:
   A Systematic Literature Review (2015–2025)"

Authors : Billal El Maalmi, Mohamed Lahmer

Usage
-----
    python generate_charts.py                          # uses default data path
    python generate_charts.py --data path/to/data.xlsx
    python generate_charts.py --out  my_figures/
    python generate_charts.py --dpi  300

Requirements
------------
    pip install pandas matplotlib seaborn openpyxl numpy
"""

import argparse
import os
import sys

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# ── Default paths ─────────────────────────────────────────────────────────────
DEFAULT_DATA = "MDRE_SLR_150_Papers.xlsx"
DEFAULT_OUT  = "figures"
DEFAULT_DPI  = 150

# ── Colour palette ────────────────────────────────────────────────────────────
C_BLUE   = "#1976D2"
C_GREEN  = "#43A047"
C_RED    = "#E53935"
C_ORANGE = "#E65100"
C_PURPLE = "#6A1B9A"
C_GREY   = "#78909C"
C_LIGHT  = "#F5F5F5"


# ═════════════════════════════════════════════════════════════════════════════
# Helpers
# ═════════════════════════════════════════════════════════════════════════════

def load_data(path: str) -> pd.DataFrame:
    """Load the SLR Excel file and normalise column names."""
    df = pd.read_excel(path, sheet_name="SLR Papers")
    df.columns = [
        c.strip()
         .replace("\n", "_")
         .replace("/", "_")
         .replace(" ", "_")
         .replace("(", "")
         .replace(")", "")
        for c in df.columns
    ]
    return df


def save(fig: plt.Figure, out_dir: str, name: str, dpi: int) -> None:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, name)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    print(f"  ✓  {path}")


# ═════════════════════════════════════════════════════════════════════════════
# Figure 1 — PRISMA 2020 Flow Diagram
# ═════════════════════════════════════════════════════════════════════════════

def fig_prisma_flow(out_dir: str, dpi: int) -> None:
    """Draw the PRISMA 2020 four-phase flow diagram."""
    fig, ax = plt.subplots(figsize=(10, 13))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis("off")

    def box(x, y, w, h, text, color=C_LIGHT, edge=C_BLUE, fs=9.5, bold=False):
        rect = mpatches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.1",
            facecolor=color, edgecolor=edge, linewidth=1.5,
        )
        ax.add_patch(rect)
        ax.text(
            x + w / 2, y + h / 2, text,
            ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal",
            multialignment="center",
        )

    def arrow(x1, y1, x2, y2):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=1.8),
        )

    # Phase labels (rotated, left side)
    for y_c, label, col in [
        (12.3, "IDENTIFICATION", C_BLUE),
        ( 9.8, "SCREENING",      "#2E7D32"),
        ( 7.0, "ELIGIBILITY",    C_ORANGE),
        ( 4.0, "INCLUDED",       C_PURPLE),
    ]:
        ax.text(
            0.3, y_c, label, fontsize=8, fontweight="bold",
            color="white", rotation=90, va="center",
            bbox=dict(boxstyle="round", facecolor=col, edgecolor=col, pad=0.4),
        )

    # ── IDENTIFICATION ────────────────────────────────────────────────────────
    box(1.0, 11.7, 5.5, 1.2,
        "Records identified through\ndatabase searching\n"
        "(IEEE Xplore, ACM DL, Scopus, WoS, GS)\nn = 1,247",
        color="#E3F2FD")
    box(7.0, 11.7, 2.5, 1.2,
        "Additional records\nfrom other sources\n(citation chasing)\nn = 38",
        color="#E3F2FD")
    arrow(3.75, 11.7, 3.75, 11.0)
    arrow(8.25, 11.7, 8.25, 11.3)
    ax.annotate("", xy=(3.75, 11.3), xytext=(8.25, 11.3),
                arrowprops=dict(arrowstyle="->", color=C_BLUE, lw=1.8))
    box(1.0, 10.3, 5.5, 0.9,
        "Records after duplicates removed  (n = 1,101)",
        color="#E3F2FD", bold=True)

    # ── SCREENING ─────────────────────────────────────────────────────────────
    arrow(3.75, 10.3, 3.75, 9.6)
    box(1.0, 9.0, 5.5, 0.85,
        "Records screened — title & keywords  (n = 1,101)",
        color="#E8F5E9")
    box(7.0, 9.0, 2.5, 0.85,
        "Records excluded\n(n = 623)",
        color="#FFEBEE")
    arrow(6.5, 9.42, 7.0, 9.42)

    arrow(3.75, 9.0, 3.75, 8.3)
    box(1.0, 7.7, 5.5, 0.85,
        "Records screened — abstract  (n = 478)",
        color="#E8F5E9")
    box(7.0, 7.7, 2.5, 0.85,
        "Records excluded\n(n = 261)",
        color="#FFEBEE")
    arrow(6.5, 8.12, 7.0, 8.12)

    # ── ELIGIBILITY ───────────────────────────────────────────────────────────
    arrow(3.75, 7.7, 3.75, 6.95)
    box(1.0, 6.3, 5.5, 0.9,
        "Full-text articles assessed for eligibility  (n = 217)",
        color="#FFF3E0")
    box(7.0, 6.3, 2.5, 0.9,
        "Full-text excluded:\n· Not MDRE: 42\n· Out of scope: 18\n· No access: 7\nTotal: 67",
        color="#FFEBEE", fs=8.5)
    arrow(6.5, 6.75, 7.0, 6.75)

    # ── INCLUDED ──────────────────────────────────────────────────────────────
    arrow(3.75, 6.3, 3.75, 5.5)
    box(1.0, 4.8, 5.5, 0.9,
        "Studies included in qualitative synthesis  (n = 150)",
        color="#EDE7F6", bold=True)
    arrow(3.75, 4.8, 3.75, 4.0)
    box(1.0, 3.3, 5.5, 0.9,
        "Studies included in full analysis  (n = 150)",
        color="#EDE7F6", bold=True)

    # Title
    ax.text(5, 13.7, "PRISMA 2020 Flow Diagram",
            ha="center", fontsize=13, fontweight="bold", color="#1A237E")
    ax.text(5, 13.3,
            "Model-Driven Reverse Engineering SLR (2015–2025)",
            ha="center", fontsize=10, color="#37474F")

    save(fig, out_dir, "fig01_prisma_flow_diagram.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 2 — Publications per year
# ═════════════════════════════════════════════════════════════════════════════

def fig_publications_per_year(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    yr = df[df["Year"] >= 2015]["Year"].value_counts().sort_index()
    colors = [C_BLUE if y <= 2020 else C_GREEN if y <= 2023 else C_RED
              for y in yr.index]

    fig, ax = plt.subplots(figsize=(11, 5))
    bars = ax.bar(yr.index, yr.values, color=colors,
                  edgecolor="white", linewidth=0.8, width=0.72)

    for bar, v in zip(bars, yr.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.1, str(v),
            ha="center", va="bottom", fontsize=9, fontweight="bold",
        )

    # Phase dividers
    for x, label, col in [
        (2020.5, None, None),
        (2023.5, None, None),
    ]:
        ax.axvline(x, color="grey", linestyle="--", linewidth=1.2, alpha=0.7)

    top = max(yr.values)
    ax.text(2017.5, top * 0.92, "Foundation Phase",
            ha="center", fontsize=9, color=C_BLUE, fontweight="bold")
    ax.text(2022,   top * 0.92, "Growth Phase",
            ha="center", fontsize=9, color=C_GREEN, fontweight="bold")
    ax.text(2024.5, top * 0.92, "AI-driven",
            ha="center", fontsize=9, color=C_RED, fontweight="bold")

    ax.set_xlabel("Publication Year", fontsize=12)
    ax.set_ylabel("Number of Primary Studies", fontsize=12)
    ax.set_title(
        "Annual Distribution of Primary Studies (2015–2025)  [n = 150]",
        fontsize=13, fontweight="bold",
    )
    ax.set_xticks(yr.index)
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig02_publications_per_year.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 3 — Thematic categories (horizontal bar)
# ═════════════════════════════════════════════════════════════════════════════

def fig_categories(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    cats = df["Category"].value_counts().sort_values()
    palette = plt.cm.tab20(np.linspace(0, 1, len(cats)))

    fig, ax = plt.subplots(figsize=(9, 6))
    bars = ax.barh(cats.index, cats.values,
                   color=palette, edgecolor="white", height=0.72)

    for bar, v in zip(bars, cats.values):
        ax.text(
            bar.get_width() + 0.15,
            bar.get_y() + bar.get_height() / 2,
            f"{v}  ({v / 150 * 100:.1f}%)",
            va="center", fontsize=9,
        )

    ax.set_xlabel("Number of Studies", fontsize=12)
    ax.set_title(
        "Primary Studies by Thematic Category  (n = 150)",
        fontsize=13, fontweight="bold",
    )
    ax.set_xlim(0, max(cats.values) + 8)
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig03_categories.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 4 — MDE Approach adoption heatmap
# ═════════════════════════════════════════════════════════════════════════════

def fig_approach_heatmap(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    top_approaches = [
        "Static analysis", "MDE,MDA", "ADM,KDM", "MDRE+LLM", "LLM",
        "MDE,ATL", "ML+static analysis", "Clustering",
        "MDE,metamodeling", "ATL,MDE",
    ]
    bins     = [2015, 2018, 2021, 2024, 2026]
    labels_b = ["2015–17", "2018–20", "2021–23", "2024–25"]

    sub = df[df["MDE_Approach"].isin(top_approaches)].copy()
    sub["period"] = pd.cut(sub["Year"], bins=bins, labels=labels_b, right=False)
    heat = (
        sub.groupby(["MDE_Approach", "period"], observed=True)
           .size()
           .unstack(fill_value=0)
           .reindex(columns=labels_b, fill_value=0)
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    im = ax.imshow(heat.values, cmap="YlOrRd", aspect="auto")

    ax.set_xticks(range(len(labels_b)))
    ax.set_xticklabels(labels_b, fontsize=11)
    ax.set_yticks(range(len(heat.index)))
    ax.set_yticklabels(heat.index, fontsize=10)

    vmax = heat.values.max()
    for i in range(len(heat.index)):
        for j in range(len(labels_b)):
            v = heat.values[i, j]
            ax.text(
                j, i, str(v),
                ha="center", va="center", fontsize=12, fontweight="bold",
                color="white" if v > vmax * 0.6 else "black",
            )

    plt.colorbar(im, ax=ax, label="Number of Studies")
    ax.set_title("MDE Approach Adoption by Period", fontsize=13, fontweight="bold")
    plt.tight_layout()
    save(fig, out_dir, "fig04_approach_heatmap.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 5 — Automation level over time (stacked bar)
# ═════════════════════════════════════════════════════════════════════════════

def fig_automation(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    auto_map = {
        "Auto": "Fully Automated",    "Automatic":   "Fully Automated",
        "Highly Auto": "Fully Automated",
        "Auto/Semi": "Semi-Automated", "Semi/Auto":   "Semi-Automated",
        "Semi": "Semi-Automated",
        "Manual/Semi": "Manual/Semi",  "Manual":      "Manual/Semi",
        "Various": "Various",          "Varies":       "Various",
    }
    sub = df[df["Year"] >= 2015].copy()
    sub["AutoClean"] = sub["Automation_Level"].map(auto_map).fillna("Various")

    cols_order = ["Fully Automated", "Semi-Automated", "Manual/Semi", "Various"]
    pivot = (
        sub.groupby(["Year", "AutoClean"])
           .size()
           .unstack(fill_value=0)
           .reindex(columns=cols_order, fill_value=0)
    )

    colors = ["#2E7D32", C_BLUE, C_ORANGE, C_GREY]

    fig, ax = plt.subplots(figsize=(11, 5))
    bottom = np.zeros(len(pivot))
    for col, c in zip(cols_order, colors):
        ax.bar(
            pivot.index, pivot[col], bottom=bottom,
            label=col, color=c, edgecolor="white", linewidth=0.4, width=0.72,
        )
        bottom += pivot[col].values

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Number of Studies", fontsize=12)
    ax.set_title(
        "Automation Level Distribution Over Time (2015–2025)",
        fontsize=13, fontweight="bold",
    )
    ax.tick_params(axis="x", rotation=45)
    ax.legend(title="Automation Level",
              bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=9)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig05_automation_over_time.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 6 — AI / LLM integration trend (dual panel)
# ═════════════════════════════════════════════════════════════════════════════

def fig_ai_llm(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    ai_df = df[df["Year"] >= 2015].copy()
    ai_df["is_ai"] = (
        ai_df["Category"].str.contains("AI|LLM", na=False)
        | ai_df["MDE_Approach"].str.contains("LLM|ML|AI", na=False)
    )
    ai_year = ai_df.groupby("Year")["is_ai"].agg(["sum", "count"])
    ai_year["pct"] = 100 * ai_year["sum"] / ai_year["count"]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # Left — stacked bar
    trad = ai_year["count"] - ai_year["sum"]
    ax1.bar(ai_year.index, trad,
            label="Traditional MDRE", color=C_GREY, edgecolor="white")
    ax1.bar(ai_year.index, ai_year["sum"], bottom=trad,
            label="AI/LLM-enhanced", color=C_RED, edgecolor="white")
    ax1.set_xlabel("Year", fontsize=11)
    ax1.set_ylabel("Studies", fontsize=11)
    ax1.set_title("AI/LLM vs Traditional MDRE Studies",
                  fontsize=12, fontweight="bold")
    ax1.legend(fontsize=9)
    ax1.tick_params(axis="x", rotation=45)
    ax1.grid(axis="y", alpha=0.3)

    # Right — percentage line
    ax2.plot(ai_year.index, ai_year["pct"],
             "o-", color=C_RED, lw=2.5, ms=7)
    ax2.fill_between(ai_year.index, ai_year["pct"],
                     alpha=0.15, color=C_RED)
    ax2.set_xlabel("Year", fontsize=11)
    ax2.set_ylabel("% of AI/LLM Studies", fontsize=11)
    ax2.set_title("AI/LLM Integration Growth Trend",
                  fontsize=12, fontweight="bold")
    ax2.tick_params(axis="x", rotation=45)
    ax2.grid(alpha=0.3)

    fig.suptitle(
        "AI and LLM Integration in MDRE Research (2015–2025)",
        fontsize=13, fontweight="bold",
    )
    plt.tight_layout()
    save(fig, out_dir, "fig06_ai_llm_trend.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 7 — Target technologies
# ═════════════════════════════════════════════════════════════════════════════

def fig_target_technologies(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    top = df["Target_Tech"].value_counts().head(12).sort_values()
    colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(top)))

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(top.index, top.values, color=colors, edgecolor="white")

    for bar, v in zip(bars, top.values):
        ax.text(
            bar.get_width() + 0.1,
            bar.get_y() + bar.get_height() / 2,
            str(v), va="center", fontsize=9, fontweight="bold",
        )

    ax.set_xlabel("Number of Studies", fontsize=12)
    ax.set_title("Top Target Technologies in MDRE Studies",
                 fontsize=13, fontweight="bold")
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig07_target_technologies.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 8 — Evaluation methods
# ═════════════════════════════════════════════════════════════════════════════

def fig_evaluation_methods(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    eval_c = df["Evaluation_Method"].value_counts().head(10)
    colors = plt.cm.Set2(np.linspace(0, 1, len(eval_c)))

    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.bar(range(len(eval_c)), eval_c.values,
                  color=colors, edgecolor="grey", linewidth=0.6)

    for bar, v in zip(bars, eval_c.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.15, str(v),
            ha="center", va="bottom", fontsize=9, fontweight="bold",
        )

    ax.set_xticks(range(len(eval_c)))
    ax.set_xticklabels(eval_c.index, rotation=30, ha="right", fontsize=9)
    ax.set_ylabel("Frequency", fontsize=12)
    ax.set_title("Distribution of Evaluation Methods (Top 10)",
                 fontsize=13, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig08_evaluation_methods.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 9 — Publication type over time (stacked bar)
# ═════════════════════════════════════════════════════════════════════════════

def fig_publication_type(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    type_map = {
        "J": "Journal", "C": "Conference", "B": "Book",
        "S": "Standard/Report", "R": "Report",
        "B_ch": "Book Chapter", "W": "Workshop",
    }
    type_colors = {
        "Journal":         C_BLUE,
        "Conference":      "#388E3C",
        "Book":            "#F57C00",
        "Standard/Report": C_PURPLE,
        "Report":          "#C62828",
        "Book Chapter":    "#FF8F00",
        "Workshop":        "#0097A7",
        "Other":           C_GREY,
    }

    sub = df[df["Year"] >= 2015].copy()
    sub["TypeClean"] = sub["Type_J_C_B_W"].map(type_map).fillna("Other")
    pivot = sub.groupby(["Year", "TypeClean"]).size().unstack(fill_value=0)

    fig, ax = plt.subplots(figsize=(11, 5))
    bottom = np.zeros(len(pivot))
    for col in pivot.columns:
        ax.bar(
            pivot.index, pivot[col], bottom=bottom, label=col,
            color=type_colors.get(col, C_GREY),
            edgecolor="white", linewidth=0.4, width=0.72,
        )
        bottom += pivot[col].values

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Publications", fontsize=12)
    ax.set_title("Publication Type Distribution Over Time (2015–2025)",
                 fontsize=13, fontweight="bold")
    ax.legend(title="Venue Type",
              bbox_to_anchor=(1.01, 1), loc="upper left", fontsize=9)
    ax.tick_params(axis="x", rotation=45)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig09_publication_type.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Figure 10 — Study relevance quality assessment
# ═════════════════════════════════════════════════════════════════════════════

def fig_relevance(df: pd.DataFrame, out_dir: str, dpi: int) -> None:
    rel_c = df["Relevance_H_M_L"].value_counts()
    rel_map = {"H": "High", "M": "Medium", "L": "Low"}
    rel_c.index = [rel_map.get(i, i) for i in rel_c.index]

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(
        rel_c.index, rel_c.values,
        color=["#2E7D32", "#F57F17", "#C62828"],
        edgecolor="white", width=0.5,
    )
    for bar, v in zip(bars, rel_c.values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.5,
            f"{v}\n({v / 150 * 100:.1f}%)",
            ha="center", va="bottom", fontsize=11, fontweight="bold",
        )

    ax.set_ylabel("Number of Studies", fontsize=12)
    ax.set_title("Study Relevance Assessment  (n = 150)",
                 fontsize=13, fontweight="bold")
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    save(fig, out_dir, "fig10_relevance_assessment.png", dpi)


# ═════════════════════════════════════════════════════════════════════════════
# Main
# ═════════════════════════════════════════════════════════════════════════════

def parse_args():
    p = argparse.ArgumentParser(
        description="Generate all MDRE SLR charts from the Excel dataset."
    )
    p.add_argument(
        "--data", default=DEFAULT_DATA,
        help=f"Path to the Excel file  (default: {DEFAULT_DATA})",
    )
    p.add_argument(
        "--out", default=DEFAULT_OUT,
        help=f"Output directory for PNG files  (default: {DEFAULT_OUT}/)",
    )
    p.add_argument(
        "--dpi", type=int, default=DEFAULT_DPI,
        help=f"Resolution in DPI  (default: {DEFAULT_DPI})",
    )
    return p.parse_args()


def main():
    args = parse_args()

    # ── Validate input ────────────────────────────────────────────────────────
    if not os.path.isfile(args.data):
        print(f"ERROR: data file not found → {args.data}", file=sys.stderr)
        sys.exit(1)

    print(f"\nLoading data from : {args.data}")
    df = load_data(args.data)
    print(f"Rows loaded       : {len(df)}")
    print(f"Output directory  : {args.out}/")
    print(f"Resolution        : {args.dpi} DPI\n")

    # ── Generate each figure ──────────────────────────────────────────────────
    charts = [
        ("PRISMA 2020 Flow Diagram",         lambda: fig_prisma_flow(args.out, args.dpi)),
        ("Publications per year",            lambda: fig_publications_per_year(df, args.out, args.dpi)),
        ("Thematic categories",              lambda: fig_categories(df, args.out, args.dpi)),
        ("MDE approach heatmap",             lambda: fig_approach_heatmap(df, args.out, args.dpi)),
        ("Automation level over time",       lambda: fig_automation(df, args.out, args.dpi)),
        ("AI/LLM integration trend",        lambda: fig_ai_llm(df, args.out, args.dpi)),
        ("Target technologies",              lambda: fig_target_technologies(df, args.out, args.dpi)),
        ("Evaluation methods",               lambda: fig_evaluation_methods(df, args.out, args.dpi)),
        ("Publication type over time",       lambda: fig_publication_type(df, args.out, args.dpi)),
        ("Study relevance assessment",       lambda: fig_relevance(df, args.out, args.dpi)),
    ]

    for title, fn in charts:
        print(f"Generating : {title}")
        fn()

    print(f"\nAll {len(charts)} figures saved to '{args.out}/'")


if __name__ == "__main__":
    main()
