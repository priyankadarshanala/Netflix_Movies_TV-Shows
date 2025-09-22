import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# 1. Check missing values
print("Missing values per column:\n", df.isnull().sum())

# 2. Handle missing values
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Unknown')
df['country'] = df['country'].fillna('Unknown')
# Drop rows where 'date_added' is missing
df = df.dropna(subset=['date_added'])

# 3. Remove duplicate rows
df = df.drop_duplicates()

# 4. Standardize 'date_added' column format
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
df['date_added'] = df['date_added'].dt.strftime('%d-%m-%Y')

# 5. Standardize text columns (optional: strip spaces)
text_cols = ['type', 'title', 'director', 'cast', 'country', 'rating', 'duration', 'listed_in', 'description']
for col in text_cols:
    df[col] = df[col].astype(str).str.strip()

# 6. Rename columns: lowercase and replace spaces with underscores
df.columns = df.columns.str.lower().str.replace(' ', '_')

# 7. Correct data types
df['release_year'] = df['release_year'].astype(int)

# 8. Save cleaned dataset
df.to_csv("netflix_titles_cleaned.csv", index=False)

# Display first 5 rows of cleaned dataset
print("\nCleaned Dataset:\n", df.head())
