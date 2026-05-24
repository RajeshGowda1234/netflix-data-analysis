"""
=============================================================
 Netflix Data Analysis — Data Cleaning & Preprocessing
=============================================================
 Author  : Data Analyst Portfolio Project
 Dataset : Netflix Movies and TV Shows (Kaggle)
 Purpose : Clean raw data, engineer features, prepare for EDA
=============================================================
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────
# 1. LOAD DATA
# ─────────────────────────────────────────────────────────────

def load_data(filepath: str) -> pd.DataFrame:
    """Load the Netflix CSV dataset and return a DataFrame."""
    df = pd.read_csv(filepath)
    print(f"✅ Data Loaded: {df.shape[0]:,} rows × {df.shape[1]} columns")
    return df


# ─────────────────────────────────────────────────────────────
# 2. NULL ANALYSIS
# ─────────────────────────────────────────────────────────────

def null_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compute missing value statistics for each column.
    Returns a summary DataFrame sorted by % missing.
    """
    null_counts = df.isnull().sum()
    null_pct    = (null_counts / len(df) * 100).round(2)

    null_report = pd.DataFrame({
        "Column"        : null_counts.index,
        "Missing Count" : null_counts.values,
        "Missing %"     : null_pct.values
    }).query("`Missing Count` > 0").sort_values("Missing %", ascending=False)

    print("\n📊 NULL ANALYSIS")
    print("=" * 45)
    print(null_report.to_string(index=False))
    return null_report


# ─────────────────────────────────────────────────────────────
# 3. HANDLE MISSING VALUES
# ─────────────────────────────────────────────────────────────

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Strategy:
      - director  → fill with 'Unknown Director'
      - cast       → fill with 'Cast Not Available'
      - country   → fill with 'Unknown'
      - date_added → fill with 'Unknown Date'
      - rating    → fill with most frequent rating (mode)
      - duration  → drop rows (very few, critical column)
    """
    df = df.copy()

    # Categorical text columns — use descriptive placeholders
    df["director"]   = df["director"].fillna("Unknown Director")
    df["cast"]       = df["cast"].fillna("Cast Not Available")
    df["country"]    = df["country"].fillna("Unknown")
    df["date_added"] = df["date_added"].fillna("Unknown Date")

    # Rating — impute with mode
    mode_rating = df["rating"].mode()[0]
    df["rating"] = df["rating"].fillna(mode_rating)

    # Duration — drop the rare nulls (usually < 0.1%)
    before = len(df)
    df.dropna(subset=["duration"], inplace=True)
    after  = len(df)
    if before != after:
        print(f"   ⚠️  Dropped {before - after} rows with null duration")

    print(f"\n✅ Missing Values Handled — Shape: {df.shape}")
    return df


# ─────────────────────────────────────────────────────────────
# 4. REMOVE DUPLICATES
# ─────────────────────────────────────────────────────────────

def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Drop fully duplicated rows and duplicate show_ids."""
    before = len(df)

    # Full-row duplicates
    df.drop_duplicates(inplace=True)

    # Duplicate show_id — keep first occurrence
    df.drop_duplicates(subset=["show_id"], keep="first", inplace=True)

    after = len(df)
    print(f"\n✅ Duplicates Removed: {before - after} rows dropped → {after:,} remain")
    return df


# ─────────────────────────────────────────────────────────────
# 5. DATA TYPE CONVERSION
# ─────────────────────────────────────────────────────────────

def convert_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert columns to appropriate data types:
      - release_year → int
      - date_added   → datetime (where parseable)
      - type, rating → category  (saves memory)
    """
    df = df.copy()

    # release_year: ensure integer
    df["release_year"] = pd.to_numeric(df["release_year"], errors="coerce").astype("Int64")

    # date_added: parse to datetime, keep NaT for unknowns
    df["date_added"] = df["date_added"].replace("Unknown Date", np.nan)
    df["date_added"] = pd.to_datetime(df["date_added"], format="%B %d, %Y", errors="coerce")

    # Low-cardinality string columns → category
    for col in ["type", "rating"]:
        df[col] = df[col].astype("category")

    print(f"\n✅ Data Types Converted")
    print(df.dtypes[["type", "release_year", "date_added", "rating"]])
    return df


# ─────────────────────────────────────────────────────────────
# 6. FEATURE ENGINEERING
# ─────────────────────────────────────────────────────────────

def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create new analytical features:
      - year_added     : year Netflix added the title
      - month_added    : month Netflix added the title
      - month_name     : human-readable month
      - duration_int   : numeric duration (minutes or seasons)
      - duration_unit  : 'min' or 'Season(s)'
      - primary_genre  : first listed genre
      - primary_country: first listed country
      - is_original    : flag — added within 1 yr of release (proxy)
    """
    df = df.copy()

    # ── Date features ──────────────────────────────────────────
    df["year_added"]   = df["date_added"].dt.year.astype("Int64")
    df["month_added"]  = df["date_added"].dt.month.astype("Int64")
    df["month_name"]   = df["date_added"].dt.strftime("%b")

    # ── Duration parsing ───────────────────────────────────────
    # Example values: "120 min", "3 Seasons", "1 Season"
    df["duration_int"]  = df["duration"].str.extract(r"(\d+)").astype(float)
    df["duration_unit"] = df["duration"].str.extract(r"(\bmin\b|\bSeason)")
    df["duration_unit"] = df["duration_unit"].fillna("Season(s)")

    # ── Primary genre (first in comma-separated list) ──────────
    df["primary_genre"] = df["listed_in"].str.split(",").str[0].str.strip()

    # ── Primary country ────────────────────────────────────────
    df["primary_country"] = df["country"].str.split(",").str[0].str.strip()

    # ── Content age proxy ─────────────────────────────────────
    # Titles added to Netflix within 1 year of release ≈ likely original / recent acquisition
    df["content_age"] = df["year_added"].astype(float) - df["release_year"].astype(float)

    print(f"\n✅ Feature Engineering Complete")
    print(f"   New columns: year_added, month_added, month_name, "
          f"duration_int, duration_unit, primary_genre, primary_country, content_age")
    return df


# ─────────────────────────────────────────────────────────────
# 7. FINAL VALIDATION
# ─────────────────────────────────────────────────────────────

def validate_cleaned_data(df: pd.DataFrame) -> None:
    """Print a final summary of the cleaned dataset."""
    print("\n" + "=" * 55)
    print("  CLEANED DATASET SUMMARY")
    print("=" * 55)
    print(f"  Shape            : {df.shape[0]:,} rows × {df.shape[1]} columns")
    print(f"  Movies           : {(df['type'] == 'Movie').sum():,}")
    print(f"  TV Shows         : {(df['type'] == 'TV Show').sum():,}")
    print(f"  Year Range       : {int(df['release_year'].min())} – {int(df['release_year'].max())}")
    print(f"  Unique Countries : {df['primary_country'].nunique()}")
    print(f"  Unique Genres    : {df['primary_genre'].nunique()}")
    print(f"  Unique Directors : {df['director'].nunique()}")
    print(f"  Remaining Nulls  : {df.isnull().sum().sum()}")
    print("=" * 55)


# ─────────────────────────────────────────────────────────────
# PIPELINE — run all steps in order
# ─────────────────────────────────────────────────────────────

def run_cleaning_pipeline(filepath: str) -> pd.DataFrame:
    """
    Execute the full cleaning pipeline and return a clean DataFrame.

    Steps:
        1. Load raw data
        2. Null analysis
        3. Handle missing values
        4. Remove duplicates
        5. Convert data types
        6. Feature engineering
        7. Validation
    """
    print("\n🚀 Starting Data Cleaning Pipeline...")
    print("─" * 55)

    df = load_data(filepath)
    null_analysis(df)
    df = handle_missing_values(df)
    df = remove_duplicates(df)
    df = convert_data_types(df)
    df = engineer_features(df)
    validate_cleaned_data(df)

    # Save cleaned data
    out_path = filepath.replace("netflix_titles.csv", "netflix_cleaned.csv")
    df.to_csv(out_path, index=False)
    print(f"\n💾 Cleaned data saved → {out_path}")

    return df


# ─────────────────────────────────────────────────────────────
if __name__ == "__main__":
    cleaned_df = run_cleaning_pipeline(
        "/home/claude/netflix-data-analysis/data/netflix_titles.csv"
    )
    print("\nSample of cleaned data:")
    print(cleaned_df[["title", "type", "primary_genre",
                       "primary_country", "year_added", "duration_int"]].head(5))
