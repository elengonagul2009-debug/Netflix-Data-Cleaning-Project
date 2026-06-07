import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================
# CREATE IMAGES FOLDER
# ==========================

if not os.path.exists("images"):
    os.makedirs("images")

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_csv(r"dataset/netflix_titles.csv")

print("===================================")
print("NETFLIX DATASET ANALYSIS PROJECT")
print("===================================\n")

print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

# ==========================
# CHECK MISSING VALUES
# ==========================

print("\nMissing Values Before Cleaning:")
print(df.isnull().sum())

# ==========================
# HANDLE MISSING VALUES
# ==========================

df["director"] = df["director"].fillna("Unknown")
df["cast"] = df["cast"].fillna("Unknown")

df["country"] = df["country"].fillna(df["country"].mode()[0])

df["rating"] = df["rating"].fillna(df["rating"].mode()[0])

df["date_added"] = df["date_added"].fillna("Not Available")

# ==========================
# REMOVE DUPLICATES
# ==========================

print("\nDuplicate Rows Before Cleaning:")
print(df.duplicated().sum())

df.drop_duplicates(inplace=True)

print("\nDuplicate Rows After Cleaning:")
print(df.duplicated().sum())

# ==========================
# CHECK CLEANED DATA
# ==========================

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

# ==========================
# SAVE CLEANED DATASET
# ==========================

df.to_csv("dataset/cleaned_netflix.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")

# ==========================
# VISUALIZATION 1
# MOVIES VS TV SHOWS
# ==========================

plt.figure(figsize=(6, 4))
sns.countplot(x="type", data=df)
plt.title("Movies vs TV Shows")
plt.savefig("images/movies_vs_tvshows.png")
plt.show()

# ==========================
# VISUALIZATION 2
# TOP 10 COUNTRIES
# ==========================

top_country = df["country"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_country.plot(kind="bar")

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Count")

plt.tight_layout()
plt.savefig("images/top_countries.png")
plt.show()

# ==========================
# VISUALIZATION 3
# CONTENT BY RELEASE YEAR
# ==========================

release_year = df["release_year"].value_counts().sort_index()

plt.figure(figsize=(12, 5))
release_year.plot()

plt.title("Netflix Content Released Per Year")
plt.xlabel("Year")
plt.ylabel("Number of Titles")

plt.tight_layout()
plt.savefig("images/content_by_year.png")
plt.show()

# ==========================
# VISUALIZATION 4
# RATINGS DISTRIBUTION
# ==========================

plt.figure(figsize=(10, 6))

sns.countplot(
    y="rating",
    data=df,
    order=df["rating"].value_counts().index
)

plt.title("Content Ratings Distribution")

plt.tight_layout()
plt.savefig("images/ratings_distribution.png")
plt.show()

# ==========================
# VISUALIZATION 5
# MOVIE DURATION
# ==========================

movies = df[df["type"] == "Movie"].copy()

movies["duration_minutes"] = movies["duration"].str.replace(
    " min",
    "",
    regex=False
)

movies["duration_minutes"] = pd.to_numeric(
    movies["duration_minutes"],
    errors="coerce"
)

plt.figure(figsize=(10, 5))

sns.histplot(
    movies["duration_minutes"],
    bins=20
)

plt.title("Movie Duration Distribution")
plt.xlabel("Minutes")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("images/movie_duration.png")
plt.show()

# ==========================
# SUMMARY INSIGHTS
# ==========================

print("\n===================================")
print("KEY INSIGHTS")
print("===================================")

print("Total Content:", len(df))

print(
    "Movies:",
    len(df[df["type"] == "Movie"])
)

print(
    "TV Shows:",
    len(df[df["type"] == "TV Show"])
)

print(
    "Most Common Rating:",
    df["rating"].mode()[0]
)

print(
    "Top Country:",
    df["country"].mode()[0]
)

print(
    "Latest Release Year:",
    df["release_year"].max()
)

print("\nProject Completed Successfully!")