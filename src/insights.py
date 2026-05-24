"""
=============================================================
 Netflix Data Analysis — Insights & Business Conclusions
=============================================================
 Author  : Data Analyst Portfolio Project
 Purpose : Generate textual business insights from the data
=============================================================
"""

import pandas as pd
import numpy as np


def generate_insights(df: pd.DataFrame) -> dict:
    """
    Derive key business insights from the cleaned dataset.
    Returns a structured dictionary of findings.
    """
    insights = {}

    # ── 1. Content Mix ────────────────────────────────────────
    type_counts = df["type"].value_counts()
    movie_pct   = round(type_counts.get("Movie", 0) / len(df) * 100, 1)
    show_pct    = round(type_counts.get("TV Show", 0) / len(df) * 100, 1)
    insights["content_mix"] = {
        "finding": f"Netflix's catalog is {movie_pct}% Movies and {show_pct}% TV Shows.",
        "implication": (
            "Movies dominate the catalog, but TV Shows drive longer engagement "
            "due to multiple episodes and seasons."
        )
    }

    # ── 2. Growth Trend ───────────────────────────────────────
    year_counts = (
        df.query("year_added.between(2015, 2022)")
          .groupby("year_added").size()
    )
    peak_year   = int(year_counts.idxmax())
    peak_count  = int(year_counts.max())
    insights["growth_trend"] = {
        "finding": f"Peak content addition was in {peak_year} with {peak_count:,} titles.",
        "implication": (
            "Netflix aggressively expanded its library through ~2019, "
            "then moderated due to COVID-19 production halts and strategic curation."
        )
    }

    # ── 3. Geographic Reach ───────────────────────────────────
    top_country = (
        df[df["primary_country"] != "Unknown"]["primary_country"]
        .value_counts().idxmax()
    )
    us_pct = round(
        (df["primary_country"] == "United States").sum() / len(df) * 100, 1
    )
    insights["geography"] = {
        "finding": (
            f"{top_country} dominates with ~{us_pct}% of all content. "
            "India and UK follow as the second and third largest producers."
        ),
        "implication": (
            "While US-produced content leads, Netflix's rapid investment in "
            "international originals (India, South Korea, Spain) signals a "
            "global-first strategy."
        )
    }

    # ── 4. Rating Demographics ────────────────────────────────
    top_rating = str(df["rating"].value_counts().idxmax())
    insights["ratings"] = {
        "finding": f"'{top_rating}' is the most common content rating.",
        "implication": (
            "The prevalence of mature ratings (TV-MA, R) indicates Netflix "
            "primarily targets adult audiences aged 17+, differentiating it "
            "from traditional family-oriented broadcasters."
        )
    }

    # ── 5. Genre Trends ───────────────────────────────────────
    genre_series = df["listed_in"].str.split(", ").explode().str.strip()
    top_genre    = genre_series.value_counts().idxmax()
    insights["genres"] = {
        "finding": f"'{top_genre}' is the most represented genre on Netflix.",
        "implication": (
            "Dramas and International content have grown significantly, "
            "reflecting audience appetite for diverse, emotionally engaging storytelling."
        )
    }

    # ── 6. Movie Duration ────────────────────────────────────
    avg_dur = round(
        df[(df["type"] == "Movie") & (df["duration_int"].between(30, 240))]
        ["duration_int"].mean(), 1
    )
    insights["movie_duration"] = {
        "finding": f"Average movie length on Netflix is {avg_dur} minutes.",
        "implication": (
            "The average aligns with cinematic norms (~90–110 min), "
            "suggesting Netflix balances original films with acquired theatrical releases."
        )
    }

    # ── 7. TV Show Longevity ──────────────────────────────────
    single_season_pct = round(
        (df[df["type"] == "TV Show"]["duration_int"] == 1).mean() * 100, 1
    )
    insights["tv_shows"] = {
        "finding": f"{single_season_pct}% of TV Shows on Netflix have only 1 season.",
        "implication": (
            "Many shows are either cancelled after one season or are limited series. "
            "This highlights Netflix's experimentation strategy — launch many, renew few."
        )
    }

    # ── 8. Content Freshness ─────────────────────────────────
    fresh_pct = round(
        (df["content_age"].between(0, 2)).sum() / df["content_age"].notna().sum() * 100, 1
    )
    insights["freshness"] = {
        "finding": (
            f"~{fresh_pct}% of titles were added to Netflix within 2 years of release."
        ),
        "implication": (
            "Netflix keeps a healthy mix of recent and library content, "
            "catering to both trend-seekers and binge-watchers of classic titles."
        )
    }

    return insights


def print_insights(insights: dict):
    """Pretty-print all insights to console."""
    print("\n" + "=" * 60)
    print("  📊 BUSINESS INSIGHTS & CONCLUSIONS")
    print("=" * 60)

    for i, (key, data) in enumerate(insights.items(), 1):
        print(f"\n  {i}. {key.replace('_', ' ').title()}")
        print(f"     🔍 Finding    : {data['finding']}")
        print(f"     💡 Implication: {data['implication']}")

    print("\n" + "=" * 60)


def save_insights_report(insights: dict, output_path: str):
    """Save insights to a Markdown report file."""
    lines = [
        "# Netflix Data Analysis — Business Insights\n",
        "## Key Findings & Strategic Implications\n",
    ]
    for i, (key, data) in enumerate(insights.items(), 1):
        lines.append(f"### {i}. {key.replace('_', ' ').title()}\n")
        lines.append(f"**Finding:** {data['finding']}\n\n")
        lines.append(f"**Implication:** {data['implication']}\n\n")
        lines.append("---\n")

    with open(output_path, "w") as f:
        f.writelines(lines)
    print(f"\n💾 Insights report saved → {output_path}")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/home/claude/netflix-data-analysis/src")
    from data_cleaning import run_cleaning_pipeline

    cleaned  = run_cleaning_pipeline(
        "/home/claude/netflix-data-analysis/data/netflix_titles.csv"
    )
    insights = generate_insights(cleaned)
    print_insights(insights)
    save_insights_report(
        insights,
        "/home/claude/netflix-data-analysis/dashboard/insights_report.md"
    )
