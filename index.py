# %%
import pandas as pd

# %% [markdown]
# This cell imports pandas for loading and inspecting the dataset.

# %%
movies = pd.read_csv("netflix_movies_detailed_up_to_2025.csv")

# %% [markdown]
# This cell loads the CSV into a DataFrame named `movies`.

# %%
movies.head()

# %% [markdown]
# This cell displays the first five rows to confirm the dataset loaded correctly.

# %%
movies.info()

# %% [markdown]
# This cell shows the row count, column names, data types, and non-missing counts.

# %%
movies.describe().round()

# %% [markdown]
# This cell summarizes the numeric columns with rounded statistics.

# %%
movies.isnull().sum()

# %% [markdown]
# This cell counts missing values in each column.

# %%
movies.duplicated().sum()

# %% [markdown]
# This cell counts exact duplicate rows.

# %%
movies = movies.drop(
    [
        "show_id", "type", "director", "cast", "date_added",
        "duration", "rating", "language", "description",
        "budget", "revenue"
    ],
    axis=1
)

# %% [markdown]
# This cell removes the ID and columns outside our project scope. It keeps title, genres, country, release year, audience score, vote count, and popularity. The CSV file itself stays unchanged. The `country` field is country of origin, not Netflix availability by viewing region.

# %%
movies.head()

# %% [markdown]
# This cell previews the project-focused table after the out-of-scope columns are removed.
