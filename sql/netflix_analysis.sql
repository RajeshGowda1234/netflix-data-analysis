-- ============================================================
-- Netflix Data Analysis — SQL Queries
-- Database: SQLite | Table: netflix
-- ============================================================

-- Q1: Content Count by Type
SELECT
            type                            AS Content_Type,
            COUNT(*)                        AS Total_Titles,
            ROUND(COUNT(*) * 100.0 /
                  (SELECT COUNT(*) FROM netflix), 2) AS Percentage
        FROM netflix
        GROUP BY type
        ORDER BY Total_Titles DESC;

-- Q2: Top 10 Genres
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

-- Q3: Most Active Years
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

-- Q4: Top 10 Countries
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

-- Q5: Rating-Based Analysis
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

-- Q6: Top 10 Directors
SELECT
            director                AS Director,
            COUNT(*)                AS Title_Count,
            GROUP_CONCAT(DISTINCT type) AS Content_Types
        FROM netflix
        WHERE director != 'Unknown Director'
        GROUP BY director
        ORDER BY Title_Count DESC
        LIMIT 10;

-- Q7: Content by Decade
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

-- Q8: Monthly Additions
SELECT
            month_name              AS Month,
            month_added             AS Month_Num,
            COUNT(*)                AS Titles_Added
        FROM netflix
        WHERE month_added IS NOT NULL
        GROUP BY month_added, month_name
        ORDER BY Month_Num;

-- Q9: Avg Duration by Country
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

-- Q10: Content Freshness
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

