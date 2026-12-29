

from pathlib import Path
import pandas as pd
import re

# Project folder
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Find the original comments file
possible_files = [
    PROJECT_DIR / "data" / "comments_rows.csv",
    PROJECT_DIR / "data" / "comments_row.csv"
]

input_file = next((f for f in possible_files if f.exists()), None)

if input_file is None:
    raise FileNotFoundError("Original comments CSV file not found.")

output_file = PROJECT_DIR / "data" / "comments.csv"

# Read original comments
df = pd.read_csv(input_file)

print("Original comments:", len(df))
print("Available columns:", list(df.columns))

# Find comment text column
possible_text_columns = ["text", "comment", "commentText"]

text_column = next(
    (col for col in possible_text_columns if col in df.columns),
    None
)

if text_column is None:
    raise ValueError("Could not find the comment text column.")

# Keep every original row
# Create a separate cleaned text column
df["cleaned_text"] = df[text_column].fillna("").astype(str)

# Remove URLs from the cleaned text, not the rows
df["cleaned_text"] = df["cleaned_text"].str.replace(
    r"http\S+|www\.\S+",
    "",
    regex=True
)

# Clean extra spaces
df["cleaned_text"] = df["cleaned_text"].apply(
    lambda x: re.sub(r"\s+", " ", x).strip()
)

# Save all comments
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("Original rows:", len(df))
print("Saved rows:", len(df))
print("Saved to:", output_file)
print("Cleaning completed!")