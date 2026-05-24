"""
=============================================================
 Netflix Data Analysis — SQL Analysis Module
=============================================================
 Author  : Data Analyst Portfolio Project
 Purpose : Run SQL queries against the Netflix dataset
           using SQLite (in-memory) via Python
=============================================================
"""

import pandas as pd
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "netflix.db")


# ─────────────────────────────────────────────────────────────
# 1. LOAD DATAFRAME INTO SQLITE
# ─────────────────────────────────────────────────────────────

def load_to_sqlite(df: pd.DataFrame) -> sqlite3.Connection:
    """
    Persist the cleaned DataFrame into a SQLite database.
    Returns an open connection.
    """
    conn = sqlite3.connect(DB_PATH)
    df.to_sql("netflix", conn, if_exists="replace", index=False)
    print(f"✅ Data loaded to SQLite → {DB_PATH}")
    print(f"   Rows in DB: {conn.execute('SELECT COUNT(*) FROM netflix').fetchone()[0]:,}")
    return conn


# ─────────────────────────────────────────────────────────────
# 2. HELPER — pretty-print query results
# ─────────────────────────────────────────────────────────────

def run_query(conn: sqlite3.Connection, title: str, sql: str) -> pd.DataFrame:
    """Execute SQL, print results, and return a DataFrame."""
    print(f"\n{'=' * 55}")
    print(f"  {title}")
    print(f"{'=' * 55}")
    result = pd.read_sql_query(sql, conn)
    print(result.to_string(index=False))
    return result


# ─────────────────────────────────────────────────────────────
# 3. SQL QUERIES
# ─────────────────────────────────────────────────────────────

SQL_QUERIES = {

    # ── Q1: Total content count by type ──────────────────────
    "content_by_type": """
        SELECT
            type                            AS Content_Type,
            COUNT(*)                        AS Total_Titles,
            ROUND(COUNT(*) * 100.0 /
                  (SELECT COUNT(*) FROM netflix), 2) AS Percentage
        FROM netflix
        GROUP BY type
        ORDER BY Total_Titles DESC;
    """,

    # ── Q2: Top 10 genres ────────────────────────────────────
    "top_genres": """
        WITH genre_split AS (
            SELECT TRIM(value) AS genre
            FROM netflix,
                 json_each('["' || REPLACE(listed_in, ', ', '","') || '"]')
        )
        SELECT
            genre               AS Genre,
            COUNT(*)            AS Title_Count
        FROM genre_split
        GROUP BY genre
        ORDER BY Title_Count DESC
        LIMIT 10;
    """,

    # ── Q3: Most active years for content addition ───────────
    "most_active_years": """
        SELECT
            year_added              AS Year,
            COUNT(*)                AS Titles_Added,
            SUM(CASE WHEN type = 'Movie'   THEN 1 ELSE 0 END) AS Movies,
            SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END) AS TV_Shows
        FROM netflix
        WHERE year_added IS NOT NULL
          AND year_added BETWEEN 2015 AND 2022
        GROUP BY year_added
        ORDER BY year_added;
    """,

    # ── Q4: Top 10 content-producing countries ───────────────
    "top_countries": """
        SELECT
            primary_country         AS Country,
            COUNT(*)                AS Total_Titles,
            SUM(CASE WHEN type = 'Movie'   THEN 1 ELSE 0 END) AS Movies,
            SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END) AS TV_Shows
        FROM netflix
        WHERE primary_country NOT IN ('Unknown', '')
        GROUP BY primary_country
        ORDER BY Total_Titles DESC
        LIMIT 10;
    """,

    # ── Q5: Rating-based analysis ─────────────────────────────
    "rating_analysis": """
        SELECT
            rating                  AS Rating,
            COUNT(*)                AS Total_Titles,
            SUM(CASE WHEN type = 'Movie'   THEN 1 ELSE 0 END) AS Movies,
            SUM(CASE WHEN type = 'TV Show' THEN 1 ELSE 0 END) AS TV_Shows,
            ROUND(COUNT(*) * 100.0 /
                  (SELECT COUNT(*) FROM netflix), 2)           AS Pct_of_Catalog
        FROM netflix
        WHERE rating IS NOT NULL
        GROUP BY rating
        ORDER BY Total_Titles DESC;
    """,

    # ── Q6: Top 10 directors ──────────────────────────────────
    "top_directors": """
        SELECT
            director                AS Director,
            COUNT(*)                AS Title_Count,
            GROUP_CONCAT(DISTINCT type) AS Content_Types
        FROM netflix
        WHERE director != 'Unknown Director'
        GROUP BY director
        ORDER BY Title_Count DESC
        LIMIT 10;
    """,

    # ── Q7: Content release decade analysis ───────────────────
    "decade_analysis": """
        SELECT
            (release_year / 10) * 10    AS Decade,
            COUNT(*)                    AS Total_Titles,
            ROUND(AVG(CASE WHEN type = 'Movie'
                          THEN duration_int END), 1) AS Avg_Movie_Duration_Min
        FROM netflix
        WHERE release_year IS NOT NULL
          AND release_year BETWEEN 1950 AND 2022
        GROUP BY Decade
        ORDER BY Decade;
    """,

    # ── Q8: Month-wise content addition pattern ───────────────
    "monthly_additions": """
        SELECT
            month_name              AS Month,
            month_added             AS Month_Num,
            COUNT(*)                AS Titles_Added
        FROM netflix
        WHERE month_added IS NOT NULL
        GROUP BY month_added, month_name
        ORDER BY Month_Num;
    """,

    # ── Q9: Average movie duration by country (top 10) ────────
    "avg_duration_by_country": """
        SELECT
            primary_country         AS Country,
            ROUND(AVG(duration_int), 1) AS Avg_Duration_Min,
            COUNT(*)                AS Movie_Count
        FROM netflix
        WHERE type = 'Movie'
          AND primary_country NOT IN ('Unknown', '')
          AND duration_int IS NOT NULL
        GROUP BY primary_country
        HAVING Movie_Count >= 20
        ORDER BY Avg_Duration_Min DESC
        LIMIT 10;
    """,

    # ── Q10: Content added vs released in same year ───────────
    "fresh_vs_old_content": """
        SELECT
            CASE
                WHEN content_age = 0  THEN 'Same Year'
                WHEN content_age <= 2 THEN 'Within 2 Years'
                WHEN content_age <= 5 THEN '3–5 Years Old'
                ELSE 'More Than 5 Years Old'
            END                         AS Content_Freshness,
            COUNT(*)                    AS Titles,
            ROUND(COUNT(*) * 100.0 /
                  (SELECT COUNT(*) FROM netflix
                   WHERE content_age IS NOT NULL), 2) AS Percentage
        FROM netflix
        WHERE content_age IS NOT NULL
          AND content_age >= 0
        GROUP BY Content_Freshness
        ORDER BY Titles DESC;
    """,
}


# ─────────────────────────────────────────────────────────────
# 4. SAVE QUERIES TO .sql FILE
# ─────────────────────────────────────────────────────────────

def save_sql_file(conn: sqlite3.Connection):
    """Export all queries and results to a .sql file."""
    sql_dir = "/home/claude/netflix-data-analysis/sql"
    os.makedirs(sql_dir, exist_ok=True)

    with open(os.path.join(sql_dir, "netflix_analysis.sql"), "w") as f:
        f.write("-- ============================================================\n")
        f.write("-- Netflix Data Analysis — SQL Queries\n")
        f.write("-- Database: SQLite | Table: netflix\n")
        f.write("-- ============================================================\n\n")

        query_labels = {
            "content_by_type"       : "Q1: Content Count by Type",
            "top_genres"            : "Q2: Top 10 Genres",
            "most_active_years"     : "Q3: Most Active Years",
            "top_countries"         : "Q4: Top 10 Countries",
            "rating_analysis"       : "Q5: Rating-Based Analysis",
            "top_directors"         : "Q6: Top 10 Directors",
            "decade_analysis"       : "Q7: Content by Decade",
            "monthly_additions"     : "Q8: Monthly Additions",
            "avg_duration_by_country": "Q9: Avg Duration by Country",
            "fresh_vs_old_content"  : "Q10: Content Freshness",
        }

        for key, label in query_labels.items():
            f.write(f"-- {label}\n")
            f.write(SQL_QUERIES[key].strip())
            f.write("\n\n")

    print(f"\n💾 SQL queries saved → sql/netflix_analysis.sql")


# ─────────────────────────────────────────────────────────────
# 5. SAVE SQL RESULTS TO CSV
# ─────────────────────────────────────────────────────────────

def save_sql_results(conn: sqlite3.Connection):
    """Save each query result as a CSV for reporting."""
    out_dir = "/home/claude/netflix-data-analysis/data/sql_results"
    os.makedirs(out_dir, exist_ok=True)

    for key, sql in SQL_QUERIES.items():
        try:
            result = pd.read_sql_query(sql, conn)
            result.to_csv(os.path.join(out_dir, f"{key}.csv"), index=False)
        except Exception as e:
            print(f"   ⚠️  {key}: {e}")

    print(f"💾 SQL results saved → data/sql_results/")


# ─────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────

def run_sql_analysis(df: pd.DataFrame):
    """Load data into SQLite and run all SQL queries."""
    print("\n🗄️  Starting SQL Analysis...")
    print("─" * 55)

    conn = load_to_sqlite(df)

    for key, sql in SQL_QUERIES.items():
        label = key.replace("_", " ").title()
        try:
            run_query(conn, label, sql)
        except Exception as e:
            print(f"   ⚠️  Error in {key}: {e}")

    save_sql_file(conn)
    save_sql_results(conn)
    conn.close()
    print("\n✅ SQL Analysis Complete")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, "/home/claude/netflix-data-analysis/src")
    from data_cleaning import run_cleaning_pipeline

    cleaned = run_cleaning_pipeline(
        "/home/claude/netflix-data-analysis/data/netflix_titles.csv"
    )
    run_sql_analysis(cleaned)
