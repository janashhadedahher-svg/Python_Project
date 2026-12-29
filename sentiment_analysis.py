import pandas as pd
from transformers import pipeline
from pathlib import Path

# 1. Read the cleaned comments
input_file = Path("outputs/cleaned_comments.csv")
df = pd.read_csv(input_file)

# 2. Check that the text column exists
if "text" not in df.columns:
    raise ValueError(
        f"Cannot find 'text' column. Available columns: {list(df.columns)}"
    )

# 3. Load the Arabic sentiment model
model_name = "cardiffnlp/twitter-xlm-roberta-base-sentiment"

sentiment_model = pipeline(
    "text-classification",
    model=model_name
)

# 4. Analyze the comments
comments = df["text"].fillna("").astype(str).tolist()

results = sentiment_model(
    comments,
    batch_size=8,
    truncation=True
)

# 5. Add sentiment and confidence score
df["sentiment"] = [result["label"] for result in results]
df["sentiment_score"] = [result["score"] for result in results]

# 6. Save the results
output_file = Path("outputs/sentiment_results.csv")
df.to_csv(output_file, index=False, encoding="utf-8-sig")

print("Sentiment analysis completed!")
print("Comments analyzed:", len(df))
print("Results saved to:", output_file)
print(df[["text", "sentiment", "sentiment_score"]].head())