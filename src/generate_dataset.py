"""
Netflix Dataset Generator
Generates a realistic Netflix Movies and TV Shows dataset
matching the structure of the Kaggle Netflix dataset.
"""

import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(42)
random.seed(42)

# ── Constants ────────────────────────────────────────────────────────────────
GENRES = [
    "Dramas", "Comedies", "Action & Adventure", "Documentaries",
    "International Movies", "Thrillers", "Horror Movies", "Romantic Movies",
    "Children & Family Movies", "Stand-Up Comedy", "Crime TV Shows",
    "Kids' TV", "Anime Series", "Reality TV", "International TV Shows",
    "Sci-Fi & Fantasy", "Music & Musicals", "Sports Movies", "Classic Movies",
    "Independent Movies"
]

COUNTRIES = {
    "United States": 35, "India": 15, "United Kingdom": 8,
    "Japan": 6, "South Korea": 5, "Canada": 4, "France": 4,
    "Germany": 3, "Spain": 3, "Mexico": 3, "Australia": 2,
    "Brazil": 2, "Italy": 2, "Turkey": 2, "Others": 6
}

RATINGS = {
    "TV-MA": 30, "TV-14": 25, "TV-PG": 12, "R": 12,
    "PG-13": 8, "PG": 6, "TV-G": 4, "G": 3
}

DIRECTORS = [
    "Steven Spielberg", "Martin Scorsese", "Christopher Nolan",
    "Quentin Tarantino", "David Fincher", "James Cameron",
    "Ridley Scott", "Ava DuVernay", "Greta Gerwig", "Jordan Peele",
    "Ryan Coogler", "Alfonso Cuarón", "Bong Joon-ho", "Pedro Almodóvar",
    "Hayao Miyazaki", "Guillermo del Toro", "Denis Villeneuve",
    "Chloe Zhao", "Spike Lee", "Paul Thomas Anderson",
    np.nan, np.nan, np.nan  # some missing directors
]

CAST_POOL = [
    "Leonardo DiCaprio", "Meryl Streep", "Tom Hanks", "Scarlett Johansson",
    "Denzel Washington", "Cate Blanchett", "Brad Pitt", "Natalie Portman",
    "Morgan Freeman", "Jennifer Lawrence", "Robert Downey Jr.", "Emma Stone",
    "Will Smith", "Charlize Theron", "Matt Damon", "Viola Davis",
    "Joaquin Phoenix", "Sandra Bullock", "Chris Evans", "Margot Robbie"
]

MOVIE_TITLES = [
    "The Dark Mirror", "Echoes of Tomorrow", "Crimson Tide Rising",
    "Last Light Standing", "The Forgotten Path", "Beyond the Horizon",
    "Silent Storm", "Broken Wings", "City of Shadows", "The Last Code",
    "Fire and Ice", "Hidden Truths", "Midnight Express", "Lost Paradise",
    "The Final Act", "Distant Stars", "Under the Surface", "Edge of Time",
    "The Long Road", "Crimson Sky", "The Unseen", "Paper Walls",
    "Northern Lights", "The Empty Chair", "Glass Kingdom"
]

SHOW_TITLES = [
    "The Crown Jewels", "Dark Matter", "Stranger Lands", "The Wire Redux",
    "Breaking Barriers", "Mind Games", "The Last Kingdom", "House of Lies",
    "Outer Limits", "The Good Fight", "Night Shift", "Control Room",
    "The Diplomat", "Border Town", "The Witcher Chronicles",
    "Money Moves", "The Alliance", "Squid Season", "Hellfire Club",
    "The Watchers", "Cobra Reign", "Bridgerton Heights"
]


def weighted_choice(options_dict):
    """Pick a random key weighted by its value (percentage)."""
    keys = list(options_dict.keys())
    weights = list(options_dict.values())
    return random.choices(keys, weights=weights, k=1)[0]


def random_date(start_year=2008, end_year=2023):
    """Generate a random date string."""
    year = random.randint(start_year, end_year)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    dt = datetime(year, month, day)
    return dt.strftime("%B %d, %Y")


def random_genres(n=2):
    """Pick 1–3 random genres."""
    count = random.randint(1, n)
    return ", ".join(random.sample(GENRES, count))


def random_cast():
    """Pick 3–6 random cast members, or return NaN."""
    if random.random() < 0.05:
        return np.nan
    count = random.randint(3, 6)
    return ", ".join(random.sample(CAST_POOL, count))


def generate_netflix_dataset(n_records=8807):
    """
    Generate a realistic Netflix dataset with ~8807 rows
    matching the Kaggle Netflix dataset structure.
    """
    records = []
    show_id = 1

    for _ in range(n_records):
        content_type = random.choices(
            ["Movie", "TV Show"], weights=[69, 31]
        )[0]

        if content_type == "Movie":
            title = random.choice(MOVIE_TITLES) + f" {random.randint(1, 999)}"
            duration = f"{random.randint(60, 180)} min"
        else:
            title = random.choice(SHOW_TITLES) + f" {random.randint(1, 99)}"
            seasons = random.choices(
                [1, 2, 3, 4, 5, 6, 7, 8],
                weights=[40, 25, 15, 8, 5, 3, 2, 2]
            )[0]
            duration = f"{seasons} Season{'s' if seasons > 1 else ''}"

        release_year = random.choices(
            range(2008, 2022),
            weights=[1, 1, 2, 2, 3, 4, 5, 7, 8, 10, 12, 14, 13, 10]
        )[0]

        record = {
            "show_id": f"s{show_id}",
            "type": content_type,
            "title": title,
            "director": random.choice(DIRECTORS),
            "cast": random_cast(),
            "country": weighted_choice(COUNTRIES)
                       if random.random() > 0.03 else np.nan,
            "date_added": random_date(2014, 2023)
                          if random.random() > 0.02 else np.nan,
            "release_year": release_year,
            "rating": weighted_choice(RATINGS)
                      if random.random() > 0.01 else np.nan,
            "duration": duration,
            "listed_in": random_genres(3),
            "description": f"A compelling {content_type.lower()} that explores "
                           f"themes of {random.choice(['love', 'loss', 'power', 'survival', 'identity'])} "
                           f"in {random.choice(['modern', 'historical', 'futuristic', 'contemporary'])} times."
        }
        records.append(record)
        show_id += 1

    df = pd.DataFrame(records)
    return df


if __name__ == "__main__":
    print("Generating Netflix dataset...")
    df = generate_netflix_dataset(8807)
    df.to_csv("/home/claude/netflix-data-analysis/data/netflix_titles.csv", index=False)
    print(f"Dataset saved: {df.shape[0]} rows × {df.shape[1]} columns")
    print(df.head(3))
