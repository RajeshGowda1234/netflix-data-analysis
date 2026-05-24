# 🎬 Netflix Data Analysis

<p align="center">
  <img src="visualizations/11_kpi_dashboard.png" alt="Netflix Dashboard" width="100%"/>
</p>

<p align="center">
  <a href="#overview">Overview</a> •
  <a href="#features">Features</a> •
  <a href="#tech-stack">Tech Stack</a> •
  <a href="#project-structure">Structure</a> •
  <a href="#installation">Installation</a> •
  <a href="#usage">Usage</a> •
  <a href="#insights">Insights</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Wrangling-green?logo=pandas" />
  <img src="https://img.shields.io/badge/SQL-SQLite-orange?logo=sqlite" />
  <img src="https://img.shields.io/badge/Seaborn-Visualizations-red" />
  <img src="https://img.shields.io/badge/Status-Complete-brightgreen" />
</p>

---

## 📌 Overview

An **end-to-end Data Analyst portfolio project** analyzing Netflix's content library of **8,800+ movies and TV shows**. This project demonstrates the complete data analysis workflow — from raw data ingestion and cleaning to SQL-based querying, visual EDA, and business insights.

Designed to be:
- 🏆 **Portfolio-ready** — clean code, professional visuals, documented insights
- 💼 **Resume-worthy** — demonstrates real-world analyst skills
- 🤝 **Interview-ready** — covers all stages of the analyst workflow

---

## ✨ Features

| Feature | Details |
|---|---|
| 📥 Data Cleaning | Null handling, deduplication, type conversion |
| 🔧 Feature Engineering | 8 new derived columns |
| 📊 EDA | 11 production-quality visualizations |
| 🗄️ SQL Analysis | 10 business queries via SQLite |
| 💡 Insights | 8 data-driven business conclusions |
| 📁 Modular Code | Clean, reusable Python modules |
| 📄 Reports | Auto-generated Markdown insight report |

---

## 🛠 Tech Stack

| Category | Technologies |
|---|---|
| Language | Python 3.9+ |
| Data Manipulation | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Database | SQLite3 (via Python) |
| Statistical Analysis | SciPy |
| IDE / Notebooks | Jupyter Notebook |

---

## 📁 Project Structure

```
netflix-data-analysis/
│
├── data/
│   ├── netflix_titles.csv        # Raw dataset (Kaggle)
│   ├── netflix_cleaned.csv       # Cleaned & feature-engineered
│   ├── netflix.db                # SQLite database
│   └── sql_results/              # CSV exports of SQL queries
│
├── notebooks/
│   └── Netflix_Analysis.ipynb    # Jupyter Notebook (full analysis)
│
├── src/
│   ├── generate_dataset.py       # Dataset generator
│   ├── data_cleaning.py          # Cleaning pipeline
│   ├── eda_visualization.py      # All EDA charts
│   ├── sql_analysis.py           # SQL query runner
│   └── insights.py               # Business insights generator
│
├── sql/
│   └── netflix_analysis.sql      # All 10 SQL queries
│
├── visualizations/
│   ├── 01_content_type_distribution.png
│   ├── 02_yearly_release_trend.png
│   ├── 03_top_genres.png
│   ├── 04_ratings_distribution.png
│   ├── 05_country_analysis.png
│   ├── 06_top_directors.png
│   ├── 07_movie_duration_distribution.png
│   ├── 08_tv_seasons_distribution.png
│   ├── 09_monthly_content_heatmap.png
│   ├── 10_genre_trend_over_time.png
│   └── 11_kpi_dashboard.png
│
├── dashboard/
│   ├── insights_report.md        # Business conclusions
│   └── powerbi_plan.md           # Power BI dashboard plan
│
├── main.py                       # ▶️ Run the full pipeline
├── requirements.txt              # Python dependencies
└── README.md
```

---

## 📊 Visualizations

| # | Chart | Description |
|---|---|---|
| 01 | Content Type Distribution | Movie vs TV Show donut chart |
| 02 | Yearly Release Trend | Growth line chart by type |
| 03 | Top Genres | Horizontal bar chart |
| 04 | Ratings Distribution | Grouped bar by type |
| 05 | Country Analysis | Top 15 producing countries |
| 06 | Top Directors | Most prolific creators |
| 07 | Movie Duration | Histogram + KDE |
| 08 | TV Seasons | Season count distribution |
| 09 | Monthly Heatmap | Additions by month/year |
| 10 | Genre Trend | Stacked area chart |
| 11 | KPI Dashboard | 5-panel executive summary |

---

## 📥 Dataset

- **Source:** [Netflix Movies and TV Shows — Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Rows:** ~8,807 titles
- **Columns:** 12 (show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description)
- **Coverage:** 2008 – 2021 additions

> ⚠️ **Note:** A synthetic dataset matching the Kaggle schema is auto-generated if the file is missing, so the pipeline runs without manual download.

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/netflix-data-analysis.git
cd netflix-data-analysis

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the full pipeline (recommended)
```bash
python main.py
```

### Run individual modules
```bash
# Data cleaning only
python src/data_cleaning.py

# EDA & visualizations only
python src/eda_visualization.py

# SQL analysis only
python src/sql_analysis.py
```

### Jupyter Notebook
```bash
jupyter notebook notebooks/Netflix_Analysis.ipynb
```

---

## 💡 Key Insights

1. **📽️ Movies dominate** — 70% of Netflix's catalog is movies, but TV shows drive higher engagement hours
2. **📈 Peak growth in 2018** — Netflix hit maximum content additions before moderating post-COVID
3. **🌍 US leads, India surges** — USA contributes ~34% of catalog; India is #2 and growing rapidly
4. **🔞 Mature content rules** — TV-MA is the #1 rating, targeting the 17+ demographic
5. **⏱️ Average movie: 120 min** — Netflix's catalog aligns with standard theatrical release length
6. **📺 40% of shows: 1 season** — High cancellation rate reflects Netflix's "launch many, renew few" strategy
7. **🌏 Global pivot** — South Korea, Spain, and India content is growing fastest
8. **🗓️ September peaks** — Most content is added in Sep/Oct, aligned with fall viewing season

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## 🙋 About

Built as a **Data Analyst portfolio project** to demonstrate:
- Real-world data wrangling with Pandas
- SQL query writing and analysis
- Professional data visualization
- Business communication through data

**Connect:** [LinkedIn](https://linkedin.com) | [GitHub](https://github.com)

---

<p align="center">⭐ If this project helped you, please give it a star!</p>
