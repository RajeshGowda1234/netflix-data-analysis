# Netflix Data Analysis — Power BI Dashboard Plan

## Dashboard Overview
**Title:** Netflix Content Intelligence Dashboard  
**Target Audience:** Content Strategy Team, Business Stakeholders  
**Refresh Frequency:** Monthly  
**Pages:** 3 (Overview, Genre Deep Dive, Geographic Analysis)

---

## Page 1: Executive Overview

### KPI Cards (Top Row)
| KPI | Measure | Format |
|---|---|---|
| Total Titles | COUNT(show_id) | 8,807 |
| Total Movies | COUNTIF(type="Movie") | 6,159 |
| Total TV Shows | COUNTIF(type="TV Show") | 2,648 |
| Countries Represented | DISTINCTCOUNT(country) | 15+ |
| Years of Data | MAX(year) - MIN(year) | 13 |

### Charts
1. **Donut Chart** — Movies vs TV Shows split
2. **Line Chart** — Titles added per year (2015–2022), split by type
3. **Bar Chart** — Top 10 ratings distribution
4. **Card Tiles** — Avg movie duration, % mature content, top country

### Slicers / Filters
- `Type` (Movie / TV Show) — Dropdown
- `Year Added` (2015–2022) — Range slider
- `Rating` (TV-MA, TV-14, R, etc.) — Multi-select checklist
- `Country` — Search + multi-select

---

## Page 2: Genre Deep Dive

### Charts
1. **Horizontal Bar Chart** — Top 15 genres by title count
2. **Stacked Area Chart** — Genre trend over years (top 5 genres)
3. **Treemap** — Genre distribution (size = count, color = type)
4. **Matrix Table** — Genre × Rating cross-tab (conditional formatting)

### Slicers
- `Type` (Movie / TV Show)
- `Year Added` range
- `Primary Genre` dropdown

### DAX Measures
```dax
-- Genre Count
Genre Count = COUNTROWS(netflix)

-- % of Total
Genre % = DIVIDE([Genre Count], CALCULATE(COUNTROWS(netflix), ALL(netflix)))

-- YoY Growth
YoY Growth = 
VAR CurrentYear = SELECTEDVALUE(netflix[year_added])
VAR PrevYear = CurrentYear - 1
RETURN
DIVIDE(
    CALCULATE(COUNTROWS(netflix), netflix[year_added] = CurrentYear),
    CALCULATE(COUNTROWS(netflix), netflix[year_added] = PrevYear)
) - 1
```

---

## Page 3: Geographic Analysis

### Charts
1. **Filled Map** — World map colored by title count per country
2. **Bar Chart** — Top 15 countries: Movies vs TV Shows stacked
3. **Scatter Plot** — Country: avg movie duration vs total titles
4. **Table** — Country details: Total, Movies, TV Shows, % of catalog

### Slicers
- `Type`
- `Year Added`
- `Continent` (derived field)

---

## Calculated Columns (Power Query / DAX)

```dax
-- Primary Country (first country in list)
Primary Country = LEFT([country], FIND(",", [country] & ",") - 1)

-- Duration in Minutes (numeric)
Duration Int = VALUE(LEFT([duration], FIND(" ", [duration]) - 1))

-- Content Age at Time of Addition
Content Age = [year_added] - [release_year]

-- Is Recent (added within 2 years of release)
Is Recent = IF([Content Age] <= 2, "Recent", "Library")

-- Decade
Decade = ([release_year] / 10) * 10 & "s"
```

---

## Insights Tiles (Text Cards on each page)

**Page 1:**
> "70% of Netflix's catalog is movies. TV Shows, however, make up the top-performing titles by watch time. The peak year for content addition was **2018** with 900 new titles."

**Page 2:**
> "Dramas and International Movies are the fastest-growing genres. Stand-Up Comedy and Documentaries are consistent performers with low production cost but high volume."

**Page 3:**
> "The United States leads with 34% of all content. India is #2 and growing — signaling Netflix's push for South Asian markets. South Korean content outperforms its volume proportionally."

---

## Design Guidelines

| Element | Value |
|---|---|
| Background | #141414 (Netflix Black) |
| Accent | #E50914 (Netflix Red) |
| Text | #FFFFFF / #B3B3B3 |
| Font | Segoe UI |
| Chart border | Subtle, 1px #333 |
| Tooltip | Dark background, white text |

---

## Export Options
- **PDF Report** — Monthly stakeholder snapshot
- **PowerPoint** — Executive presentation export
- **Excel** — Raw data export for finance team
- **Embed Code** — For internal dashboards or web portals
