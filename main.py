"""
=============================================================
 Netflix Data Analysis — Main Orchestrator
=============================================================
 Run this file to execute the COMPLETE analysis pipeline:
   1. Generate dataset (if not already present)
   2. Data cleaning & feature engineering
   3. EDA & visualizations
   4. SQL analysis
   5. Business insights report
=============================================================

Usage:
    python main.py

Output:
    data/netflix_cleaned.csv
    visualizations/*.png
    sql/netflix_analysis.sql
    data/sql_results/*.csv
    dashboard/insights_report.md
"""

import os
import sys
import time

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))

RAW_DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "netflix_titles.csv")


def banner(title: str):
    """Print a section banner."""
    width = 60
    print("\n" + "─" * width)
    print(f"  {title}")
    print("─" * width)


def main():
    start_time = time.time()
    print("=" * 60)
    print("  🎬 NETFLIX DATA ANALYSIS — FULL PIPELINE")
    print("  Portfolio Project | Python + Pandas + SQL + Seaborn")
    print("=" * 60)

    # ── STEP 0: Generate dataset if missing ─────────────────
    if not os.path.exists(RAW_DATA_PATH):
        banner("STEP 0 — Generating Dataset")
        from generate_dataset import generate_netflix_dataset
        os.makedirs(os.path.dirname(RAW_DATA_PATH), exist_ok=True)
        df_raw = generate_netflix_dataset(8807)
        df_raw.to_csv(RAW_DATA_PATH, index=False)
        print(f"   ✅ Dataset generated: {len(df_raw):,} rows")
    else:
        print(f"\n✅ Raw data found: {RAW_DATA_PATH}")

    # ── STEP 1: Data Cleaning ────────────────────────────────
    banner("STEP 1 — Data Cleaning & Feature Engineering")
    from data_cleaning import run_cleaning_pipeline
    cleaned_df = run_cleaning_pipeline(RAW_DATA_PATH)

    # ── STEP 2: EDA Visualizations ───────────────────────────
    banner("STEP 2 — Exploratory Data Analysis & Visualizations")
    from eda_visualization import run_eda
    run_eda(cleaned_df)

    # ── STEP 3: SQL Analysis ─────────────────────────────────
    banner("STEP 3 — SQL Analysis")
    from sql_analysis import run_sql_analysis
    run_sql_analysis(cleaned_df)

    # ── STEP 4: Business Insights ────────────────────────────
    banner("STEP 4 — Business Insights Report")
    from insights import generate_insights, print_insights, save_insights_report
    insights = generate_insights(cleaned_df)
    print_insights(insights)

    os.makedirs(
        os.path.join(os.path.dirname(__file__), "dashboard"),
        exist_ok=True
    )
    save_insights_report(
        insights,
        os.path.join(os.path.dirname(__file__), "dashboard", "insights_report.md")
    )

    # ── DONE ────────────────────────────────────────────────
    elapsed = round(time.time() - start_time, 2)
    print("\n" + "=" * 60)
    print(f"  🏁 PIPELINE COMPLETE in {elapsed}s")
    print("=" * 60)
    print("\n  📂 Generated Files:")
    print("     data/netflix_cleaned.csv       — Cleaned dataset")
    print("     visualizations/*.png           — 11 charts")
    print("     sql/netflix_analysis.sql       — 10 SQL queries")
    print("     data/sql_results/*.csv         — Query results")
    print("     dashboard/insights_report.md  — Business insights")
    print("\n  🚀 Ready to upload to GitHub!")
    print("=" * 60)


if __name__ == "__main__":
    main()
