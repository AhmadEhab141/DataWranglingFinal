# Data Wrangling Final Project

Run `index.ipynb` from top to bottom for Python data preparation, transformation, and analysis. The notebook reads the supplied CSV and loads database definitions and analysis queries from `netflix_content_schema.sql`.

The SQL file contains the SQLite schema and query text. `netflix_content_analysis.sqlite` is the populated database file, and `netflix_content_erd.png` is the ERD image. The SVG version is available for resizing without losing clarity.

The database has five tables: `movies`, `genres`, `countries`, `movie_genres`, and `movie_countries`. The ID is kept as a database join key, and the country field represents country of origin.
