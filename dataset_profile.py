import pandas as pd

movies = pd.read_csv("netflix_movies_detailed_up_to_2025.csv")

print("Dataset structure:")
movies.info()

print("\nMissing values per column:")
print(movies.isnull().sum())

print("\nDuplicate rows:")
print(movies.duplicated().sum())
