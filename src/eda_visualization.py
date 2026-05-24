"""
=============================================================
 Netflix Data Analysis — Exploratory Data Analysis (EDA)
=============================================================
 Author  : Data Analyst Portfolio Project
 Purpose : Generate all EDA charts and statistical summaries
 Output  : PNG charts saved to /visualizations/
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.gridspec as gridspec
import seaborn as sns
import warnings
import os
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────
# GLOBAL STYLE CONFIG
# ─────────────────────────────────────────────────────────────

# Netflix brand palette
NETFLIX_RED    = "#E50914"
NETFLIX_BLACK  = "#141414"
NETFLIX_DARK   = "#221F1F"
NETFLIX_GREY   = "#B3B3B3"
NETFLIX_WHITE  = "#FFFFFF"

# Extended chart palette (colorblind-friendly)
PALETTE = [
    "#E50914", "#F5A623", "#7ED321", "#4A90E2",
    "#9013FE", "#50E3C2", "#BD10E0", "#B8E986",
    "#FF6B6B", "#4ECDC4"
]

def set_global_style():
    """Apply a dark, Netflix-inspired Matplotlib style."""
    plt.rcParams.update({
        "figure.facecolor"  : NETFLIX_BLACK,
        "axes.facecolor"    : "#1A1A1A",
        "axes.edgecolor"    : "#333333",
        "axes.labelcolor"   : NETFLIX_WHITE,
        "axes.titlecolor"   : NETFLIX_WHITE,
        "axes.titlesize"    : 14,
        "axes.labelsize"    : 11,
        "xtick.color"       : NETFLIX_GREY,
        "ytick.color"       : NETFLIX_GREY,
        "xtick.labelsize"   : 9,
        "ytick.labelsize"   : 9,
        "grid.color"        : "#2A2A2A",
        "grid.linestyle"    : "--",
        "grid.alpha"        : 0.6,
        "text.color"        : NETFLIX_WHITE,
        "legend.facecolor"  : "#1A1A1A",
        "legend.edgecolor"  : "#333333",
        "figure.dpi"        : 150,
        "savefig.dpi"       : 150,
        "savefig.facecolor" : NETFLIX_BLACK,
        "savefig.bbox"      : "tight",
        "font.family"       : "DejaVu Sans",
    })

VIZ_DIR = "/home/claude/netflix-data-analysis/visualizations"
os.makedirs(VIZ_DIR, exist_ok=True)


def save_fig(filename: str):
    path = os.path.join(VIZ_DIR, filename)
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print(f"   💾 Saved → {filename}")


# ─────────────────────────────────────────────────────────────
# CHART 1 — Movies vs TV Shows Distribution
# ─────────────────────────────────────────────────────────────

def plot_content_type_distribution(df: pd.DataFrame):
    """Donut chart — proportion of Movies vs TV Shows."""
    set_global_style()
    counts = df["type"].value_counts()
    labels = counts.index.tolist()
    sizes  = counts.values

    fig, ax = plt.subplots(figsize=(7, 7))

    wedge_props = {"width": 0.5, "edgecolor": NETFLIX_BLACK, "linewidth": 3}
    colors      = [NETFLIX_RED, "#F5A623"]

    wedges, texts, autotexts = ax.pie(
        sizes,
        labels=None,
        autopct="%1.1f%%",
        startangle=90,
        colors=colors,
        wedgeprops=wedge_props,
        pctdistance=0.75,
        textprops={"color": NETFLIX_WHITE, "fontsize": 14, "fontweight": "bold"}
    )

    # Center annotation
    ax.text(0, 0, f"{sum(sizes):,}\nTitles",
            ha="center", va="center", fontsize=16,
            fontweight="bold", color=NETFLIX_WHITE)

    legend_patches = [
        mpatches.Patch(color=colors[i], label=f"{labels[i]}  ({sizes[i]:,})")
        for i in range(len(labels))
    ]
    ax.legend(handles=legend_patches, loc="lower center",
              ncol=2, fontsize=11, framealpha=0.2,
              bbox_to_anchor=(0.5, -0.05))

    ax.set_title("Movies vs TV Shows on Netflix",
                 fontsize=16, fontweight="bold", pad=20, color=NETFLIX_WHITE)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("01_content_type_distribution.png")


# ─────────────────────────────────────────────────────────────
# CHART 2 — Yearly Content Release Trend
# ─────────────────────────────────────────────────────────────

def plot_yearly_release_trend(df: pd.DataFrame):
    """Line chart — content added to Netflix per year."""
    set_global_style()

    # Filter sensible years
    yearly = (
        df[df["year_added"].between(2015, 2022)]
        .groupby(["year_added", "type"])
        .size()
        .reset_index(name="count")
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    colors = {"Movie": NETFLIX_RED, "TV Show": "#F5A623"}
    for content_type, grp in yearly.groupby("type"):
        ax.plot(grp["year_added"], grp["count"],
                marker="o", linewidth=2.5, markersize=7,
                color=colors[content_type], label=content_type)
        # Annotate last point
        last = grp.iloc[-1]
        ax.annotate(f"{int(last['count'])}",
                    xy=(last["year_added"], last["count"]),
                    xytext=(5, 5), textcoords="offset points",
                    color=colors[content_type], fontsize=9)

    ax.set_xlabel("Year Added to Netflix", fontsize=12)
    ax.set_ylabel("Number of Titles", fontsize=12)
    ax.set_title("Netflix Content Growth Over the Years",
                 fontsize=16, fontweight="bold", pad=15)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    ax.set_xticks(yearly["year_added"].unique())
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("02_yearly_release_trend.png")


# ─────────────────────────────────────────────────────────────
# CHART 3 — Top 10 Genres
# ─────────────────────────────────────────────────────────────

def plot_top_genres(df: pd.DataFrame):
    """Horizontal bar chart — top 10 genres by title count."""
    set_global_style()

    # Explode multi-genre entries
    genre_series = df["listed_in"].str.split(", ").explode().str.strip()
    top_genres   = genre_series.value_counts().head(10)

    fig, ax = plt.subplots(figsize=(11, 7))

    bars = ax.barh(
        top_genres.index[::-1],
        top_genres.values[::-1],
        color=plt.cm.Reds(np.linspace(0.4, 0.9, len(top_genres))),
        edgecolor="none", height=0.65
    )

    # Value labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width + 20, bar.get_y() + bar.get_height() / 2,
                f"{int(width):,}", va="center", ha="left",
                fontsize=9, color=NETFLIX_WHITE)

    ax.set_xlabel("Number of Titles", fontsize=12)
    ax.set_title("Top 10 Genres on Netflix",
                 fontsize=16, fontweight="bold", pad=15)
    ax.set_xlim(0, top_genres.values.max() * 1.15)
    ax.grid(axis="x", alpha=0.3)
    ax.tick_params(left=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("03_top_genres.png")


# ─────────────────────────────────────────────────────────────
# CHART 4 — Ratings Distribution
# ─────────────────────────────────────────────────────────────

def plot_ratings_distribution(df: pd.DataFrame):
    """Grouped bar chart — ratings split by content type."""
    set_global_style()

    rating_counts = (
        df.groupby(["rating", "type"])
        .size()
        .reset_index(name="count")
    )
    pivot = rating_counts.pivot(index="rating", columns="type", values="count").fillna(0)
    pivot = pivot.sort_values("Movie", ascending=False).head(8)

    x     = np.arange(len(pivot))
    width = 0.38

    fig, ax = plt.subplots(figsize=(12, 6))

    bars1 = ax.bar(x - width / 2, pivot.get("Movie", 0),
                   width, label="Movie",   color=NETFLIX_RED,   alpha=0.9)
    bars2 = ax.bar(x + width / 2, pivot.get("TV Show", 0),
                   width, label="TV Show", color="#F5A623", alpha=0.9)

    def label_bars(bars):
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.text(bar.get_x() + bar.get_width() / 2, h + 5,
                        f"{int(h):,}", ha="center", va="bottom",
                        fontsize=8, color=NETFLIX_WHITE)

    label_bars(bars1)
    label_bars(bars2)

    ax.set_xticks(x)
    ax.set_xticklabels(pivot.index, fontsize=10)
    ax.set_xlabel("Content Rating", fontsize=12)
    ax.set_ylabel("Number of Titles", fontsize=12)
    ax.set_title("Ratings Distribution by Content Type",
                 fontsize=16, fontweight="bold", pad=15)
    ax.legend(fontsize=11)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("04_ratings_distribution.png")


# ─────────────────────────────────────────────────────────────
# CHART 5 — Top 15 Content-Producing Countries
# ─────────────────────────────────────────────────────────────

def plot_country_analysis(df: pd.DataFrame):
    """Bar chart — countries with most Netflix titles."""
    set_global_style()

    country_counts = (
        df[df["primary_country"] != "Unknown"]["primary_country"]
        .value_counts()
        .head(15)
    )

    fig, ax = plt.subplots(figsize=(12, 7))

    gradient_colors = plt.cm.OrRd(np.linspace(0.3, 0.9, len(country_counts)))
    bars = ax.bar(
        range(len(country_counts)),
        country_counts.values,
        color=gradient_colors[::-1],
        edgecolor="none", width=0.7
    )

    for i, (bar, val) in enumerate(zip(bars, country_counts.values)):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 15,
                f"{val:,}", ha="center", va="bottom",
                fontsize=8, color=NETFLIX_WHITE)

    ax.set_xticks(range(len(country_counts)))
    ax.set_xticklabels(country_counts.index, rotation=35,
                       ha="right", fontsize=9)
    ax.set_ylabel("Number of Titles", fontsize=12)
    ax.set_title("Top 15 Content-Producing Countries on Netflix",
                 fontsize=16, fontweight="bold", pad=15)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("05_country_analysis.png")


# ─────────────────────────────────────────────────────────────
# CHART 6 — Top 10 Directors
# ─────────────────────────────────────────────────────────────

def plot_top_directors(df: pd.DataFrame):
    """Horizontal bar chart — directors with most titles (excl. Unknown)."""
    set_global_style()

    top_dirs = (
        df[df["director"] != "Unknown Director"]["director"]
        .value_counts()
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    colors = [NETFLIX_RED if i == 0 else "#B3B3B3" for i in range(len(top_dirs))]
    bars   = ax.barh(top_dirs.index[::-1], top_dirs.values[::-1],
                     color=colors[::-1], edgecolor="none", height=0.6)

    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.2, bar.get_y() + bar.get_height() / 2,
                str(int(w)), va="center", ha="left",
                fontsize=10, fontweight="bold", color=NETFLIX_WHITE)

    ax.set_xlabel("Number of Titles", fontsize=12)
    ax.set_title("Top 10 Directors by Number of Titles",
                 fontsize=16, fontweight="bold", pad=15)
    ax.set_xlim(0, top_dirs.values.max() * 1.2)
    ax.tick_params(left=False)
    ax.grid(axis="x", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("06_top_directors.png")


# ─────────────────────────────────────────────────────────────
# CHART 7 — Movie Duration Distribution
# ─────────────────────────────────────────────────────────────

def plot_movie_duration(df: pd.DataFrame):
    """Histogram + KDE — distribution of movie durations."""
    set_global_style()

    movies = df[(df["type"] == "Movie") & (df["duration_int"].between(30, 240))]

    fig, ax = plt.subplots(figsize=(11, 6))

    ax.hist(movies["duration_int"], bins=40, color=NETFLIX_RED,
            alpha=0.7, edgecolor="none", density=True)

    # KDE overlay
    from scipy.stats import gaussian_kde
    kde   = gaussian_kde(movies["duration_int"].dropna())
    x_val = np.linspace(30, 240, 300)
    ax.plot(x_val, kde(x_val), color="#F5A623", linewidth=2.5, label="KDE")

    median_dur = movies["duration_int"].median()
    ax.axvline(median_dur, color=NETFLIX_WHITE, linestyle="--",
               linewidth=1.5, label=f"Median: {int(median_dur)} min")

    ax.set_xlabel("Duration (minutes)", fontsize=12)
    ax.set_ylabel("Density", fontsize=12)
    ax.set_title("Distribution of Movie Durations on Netflix",
                 fontsize=16, fontweight="bold", pad=15)
    ax.legend(fontsize=11)
    ax.grid(alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("07_movie_duration_distribution.png")


# ─────────────────────────────────────────────────────────────
# CHART 8 — TV Show Seasons Distribution
# ─────────────────────────────────────────────────────────────

def plot_tv_seasons(df: pd.DataFrame):
    """Bar chart — distribution of TV show season counts."""
    set_global_style()

    shows          = df[df["type"] == "TV Show"]
    season_counts  = shows["duration_int"].value_counts().sort_index().head(8)

    fig, ax = plt.subplots(figsize=(10, 6))

    colors = [NETFLIX_RED if i == 0 else "#4A90E2" for i in range(len(season_counts))]
    bars   = ax.bar(season_counts.index.astype(int), season_counts.values,
                    color=colors, edgecolor="none", width=0.65)

    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + 5,
                f"{int(h):,}", ha="center", va="bottom",
                fontsize=9, color=NETFLIX_WHITE)

    ax.set_xlabel("Number of Seasons", fontsize=12)
    ax.set_ylabel("Number of TV Shows", fontsize=12)
    ax.set_title("TV Shows by Number of Seasons",
                 fontsize=16, fontweight="bold", pad=15)
    ax.grid(axis="y", alpha=0.3)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("08_tv_seasons_distribution.png")


# ─────────────────────────────────────────────────────────────
# CHART 9 — Monthly Content Addition Heatmap
# ─────────────────────────────────────────────────────────────

def plot_monthly_heatmap(df: pd.DataFrame):
    """Heatmap — content additions by month and year."""
    set_global_style()

    heatmap_df = (
        df.dropna(subset=["year_added", "month_added"])
          .query("year_added.between(2016, 2022)")
          .groupby(["year_added", "month_added"])
          .size()
          .reset_index(name="count")
          .pivot(index="month_added", columns="year_added", values="count")
          .fillna(0)
    )

    month_labels = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    heatmap_df.index = month_labels

    fig, ax = plt.subplots(figsize=(12, 7))

    sns.heatmap(
        heatmap_df,
        cmap="Reds",
        linewidths=0.5,
        linecolor="#141414",
        annot=True,
        fmt=".0f",
        cbar_kws={"shrink": 0.8, "label": "Titles Added"},
        ax=ax,
        annot_kws={"size": 9}
    )

    ax.set_title("Monthly Content Additions to Netflix (2016–2022)",
                 fontsize=16, fontweight="bold", pad=15)
    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Month", fontsize=12)
    ax.tick_params(axis="x", rotation=0)
    ax.tick_params(axis="y", rotation=0)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("09_monthly_content_heatmap.png")


# ─────────────────────────────────────────────────────────────
# CHART 10 — Genre Trend Over Time
# ─────────────────────────────────────────────────────────────

def plot_genre_trend(df: pd.DataFrame):
    """Stacked area chart — top 5 genres over the years."""
    set_global_style()

    top5 = (
        df["primary_genre"].value_counts().head(5).index.tolist()
    )
    trend = (
        df.query("year_added.between(2016, 2022) and primary_genre in @top5")
          .groupby(["year_added", "primary_genre"])
          .size()
          .reset_index(name="count")
          .pivot(index="year_added", columns="primary_genre", values="count")
          .fillna(0)
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    colors = PALETTE[:len(top5)]
    ax.stackplot(trend.index, trend.values.T,
                 labels=trend.columns, colors=colors, alpha=0.8)

    ax.set_xlabel("Year", fontsize=12)
    ax.set_ylabel("Number of Titles", fontsize=12)
    ax.set_title("Top 5 Genre Trends Over the Years",
                 fontsize=16, fontweight="bold", pad=15)
    ax.legend(loc="upper left", fontsize=9, ncol=2, framealpha=0.3)
    ax.grid(alpha=0.2)
    fig.patch.set_facecolor(NETFLIX_BLACK)
    save_fig("10_genre_trend_over_time.png")


# ─────────────────────────────────────────────────────────────
# CHART 11 — Summary KPI Dashboard
# ─────────────────────────────────────────────────────────────

def plot_kpi_summary(df: pd.DataFrame):
    """4-panel KPI overview dashboard."""
    set_global_style()

    fig = plt.figure(figsize=(16, 9), facecolor=NETFLIX_BLACK)
    fig.suptitle("Netflix Content Analytics — Executive Dashboard",
                 fontsize=20, fontweight="bold", color=NETFLIX_WHITE, y=0.97)

    gs = gridspec.GridSpec(2, 3, figure=fig,
                           hspace=0.45, wspace=0.35,
                           left=0.06, right=0.97,
                           top=0.90, bottom=0.07)

    # ── Panel A: Type donut ────────────────────────────────────
    ax0 = fig.add_subplot(gs[0, 0])
    counts = df["type"].value_counts()
    wedge_props = {"width": 0.5, "edgecolor": NETFLIX_BLACK, "linewidth": 2}
    ax0.pie(counts.values, colors=[NETFLIX_RED, "#F5A623"],
            wedgeprops=wedge_props, startangle=90,
            autopct="%1.1f%%",
            textprops={"color": NETFLIX_WHITE, "fontsize": 10, "fontweight": "bold"},
            pctdistance=0.75)
    ax0.set_title("Content Type Split", fontsize=12, fontweight="bold", color=NETFLIX_WHITE)
    ax0.set_facecolor("#1A1A1A")

    # ── Panel B: Yearly trend ──────────────────────────────────
    ax1 = fig.add_subplot(gs[0, 1:])
    yearly = (
        df.query("year_added.between(2015, 2022)")
          .groupby(["year_added", "type"]).size()
          .reset_index(name="count")
    )
    for ctype, color in [("Movie", NETFLIX_RED), ("TV Show", "#F5A623")]:
        grp = yearly[yearly["type"] == ctype]
        ax1.plot(grp["year_added"], grp["count"], marker="o",
                 color=color, linewidth=2, markersize=5, label=ctype)
    ax1.set_title("Content Added Per Year", fontsize=12, fontweight="bold", color=NETFLIX_WHITE)
    ax1.legend(fontsize=9)
    ax1.grid(alpha=0.2)
    ax1.set_facecolor("#1A1A1A")
    ax1.tick_params(colors=NETFLIX_GREY)

    # ── Panel C: Top genres ────────────────────────────────────
    ax2 = fig.add_subplot(gs[1, 0])
    genre_series = df["listed_in"].str.split(", ").explode().str.strip()
    top_g = genre_series.value_counts().head(6)
    ax2.barh(top_g.index[::-1], top_g.values[::-1],
             color=plt.cm.Reds(np.linspace(0.4, 0.9, 6)),
             edgecolor="none")
    ax2.set_title("Top 6 Genres", fontsize=12, fontweight="bold", color=NETFLIX_WHITE)
    ax2.tick_params(colors=NETFLIX_GREY, labelsize=8)
    ax2.set_facecolor("#1A1A1A")

    # ── Panel D: Top countries ────────────────────────────────
    ax3 = fig.add_subplot(gs[1, 1])
    top_c = df[df["primary_country"] != "Unknown"]["primary_country"].value_counts().head(6)
    ax3.barh(top_c.index[::-1], top_c.values[::-1],
             color=plt.cm.Blues(np.linspace(0.4, 0.9, 6)),
             edgecolor="none")
    ax3.set_title("Top 6 Countries", fontsize=12, fontweight="bold", color=NETFLIX_WHITE)
    ax3.tick_params(colors=NETFLIX_GREY, labelsize=8)
    ax3.set_facecolor("#1A1A1A")

    # ── Panel E: Ratings ──────────────────────────────────────
    ax4 = fig.add_subplot(gs[1, 2])
    top_r = df["rating"].value_counts().head(6)
    ax4.bar(top_r.index, top_r.values,
            color=PALETTE[:len(top_r)], edgecolor="none")
    ax4.set_title("Top Ratings", fontsize=12, fontweight="bold", color=NETFLIX_WHITE)
    ax4.tick_params(colors=NETFLIX_GREY, labelsize=8, axis="x", rotation=30)
    ax4.set_facecolor("#1A1A1A")

    save_fig("11_kpi_dashboard.png")


# ─────────────────────────────────────────────────────────────
# MAIN — run all EDA charts
# ─────────────────────────────────────────────────────────────

def run_eda(df: pd.DataFrame):
    """Execute all EDA visualizations."""
    print("\n🎨 Generating EDA Visualizations...")
    print("─" * 45)

    plot_content_type_distribution(df)
    plot_yearly_release_trend(df)
    plot_top_genres(df)
    plot_ratings_distribution(df)
    plot_country_analysis(df)
    plot_top_directors(df)
    plot_movie_duration(df)
    plot_tv_seasons(df)
    plot_monthly_heatmap(df)
    plot_genre_trend(df)
    plot_kpi_summary(df)

    print(f"\n✅ All {11} charts saved to /visualizations/")


if __name__ == "__main__":
    from data_cleaning import run_cleaning_pipeline
    cleaned = run_cleaning_pipeline(
        "/home/claude/netflix-data-analysis/data/netflix_titles.csv"
    )
    run_eda(cleaned)
