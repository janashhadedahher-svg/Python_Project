from pathlib import Path
import pandas as pd
import re
import unicodedata

PROJECT_DIR = Path(__file__).resolve().parents[2]

input_file = PROJECT_DIR / "data" / "comments_rows.csv"
output_file = PROJECT_DIR / "outputs" / "cleaned_comments.csv"

# Read original comments
df = pd.read_csv(input_file)

print("Original comments:", len(df))

# Remove empty comments
df = df.dropna(subset=["text"]).copy()

df["text"] = df["text"].astype(str).str.strip()

df = df[df["text"] != ""]

# Remove URLs
df["text"] = df["text"].str.replace(
    r"http\S+|www\.\S+",
    "",
    regex=True
)

# Remove mentions
df["text"] = df["text"].str.replace(
    r"@\w+",
    "",
    regex=True
)

# Normalize Arabic text
def normalize_arabic(text):
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[إأآا]", "ا", text)
    text = re.sub(r"ى", "ي", text)
    text = re.sub(r"ـ", "", text)
    text = re.sub(r"[\u064B-\u065F]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["cleaned_text"] = df["text"].apply(normalize_arabic)

# Remove empty comments after cleaning
df = df[df["cleaned_text"] != ""]

# Remove emoji-only comments
def has_text(text):
    return bool(re.search(r"[A-Za-z\u0600-\u06FF]", text))

df = df[df["cleaned_text"].apply(has_text)]

# Remove duplicate comments
df = df.drop_duplicates(
    subset=["cleaned_text"]
).copy()

# Anonymize usernames
if "ownerUsername" in df.columns:
    df["ownerUsername"] = [
        f"user_{i:03d}" for i in range(1, len(df) + 1)
    ]

# Remove other identifying account information
private_columns = [
    "owner/full_name",
    "owner/fbid_v2",
    "owner/id",
    "owner/profile_pic_url",
    "ownerProfilePicUrl",
    "owner/profile_pic_id"
]

df = df.drop(
    columns=private_columns,
    errors="ignore"
)

# Save cleaned comments
output_file.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("---------------------------")
print("CLEANING COMPLETED")
print("Original comments:", 510)
print("Final cleaned comments:", len(df))
print("Saved to:", output_file)