# Data Wrangling Final Project

Open `index.ipynb` and run the cells from top to bottom. The notebook loads the supplied dataset, checks and cleans the project fields, normalizes numeric values, groups scores, builds SQLite tables in memory, and runs SQL summaries.

The notebook exports `movies_transformed.csv`, `genre_summary.csv`, `country_summary.csv`, and `genre_year.csv` for the analysis and Tableau work. The movie ID is kept only as an internal SQL join key. The `country` field describes country of origin, not Netflix availability by region.

<!-- commit attribution check -->
