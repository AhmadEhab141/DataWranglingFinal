# Netflix Content Analytics

## Project files

- `Code/index.ipynb` contains the Python cleaning, transformation, and analysis.
- `Database/` contains the SQLite database, SQL schema and queries, and ERD files.
- `Report/` contains the project report and `Screenshots/` contains the supporting figures.
- `Tableau/` contains the packaged Tableau dashboard workbook.
- The source CSV and the four exported CSV files remain in the repository root.

## Run the notebook

Open `Code/index.ipynb` in Jupyter or VS Code and run the cells from top to bottom with the working directory set to `Code`. The notebook reads the source CSV from the repository root and the SQL file from `Database`. It writes the four CSV outputs back to the repository root.

The notebook uses pandas, NumPy, Matplotlib, and Python's sqlite3 module. It creates an in-memory SQLite connection during execution. The saved database is `Database/netflix_content_analysis.sqlite`.

## Database

The five tables are `movies`, `genres`, `countries`, `movie_genres`, and `movie_countries`. The link tables connect each movie to its genres and countries of origin. Country of origin does not indicate viewing availability.

The SQL file contains the schema and named analysis queries. The DBML file can be opened in dbdiagram.io. The ERD images show the relationships.

## Tableau and report

Open the packaged workbook in `Tableau/`. The report and its figure screenshots are in `Report/`. The original dataset is `netflix_movies_detailed_up_to_2025.csv`.
