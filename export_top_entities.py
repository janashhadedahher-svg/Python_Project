import json
import pandas as pd
from collections import Counter
from pathlib import Path

input_file = Path("outputs/text_results.csv")
output_file = Path("outputs/top_10_entities.csv")

df = pd.read_csv(input_file)

entity_counts = {
    "PER": Counter(),
    "LOC": Counter(),
    "ORG": Counter()
}

for value in df["entities"].dropna():

    entities = json.loads(value)

    for entity in entities:

        label = entity["label"]
        word = entity["text"]

        if label in entity_counts:
            entity_counts[label][word] += 1

rows = []

for label, counter in entity_counts.items():

    for word, count in counter.most_common(10):

        rows.append({
            "entity_type": label,
            "entity": word,
            "frequency": count
        })

result = pd.DataFrame(rows)

result.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("Top 10 entities saved!")
print(result)