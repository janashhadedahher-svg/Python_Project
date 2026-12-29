# Hallab Project 1 — Comments Analysis

## Project Overview
This project analyzes Arabic and multilingual social media comments using Natural Language Processing (NLP).

## Dataset
The original dataset contains 510 collected comments.

After cleaning and preprocessing, 304 comments remained in the current analysis dataset.

## Text Analysis
The project uses:
- CAMeL-Lab Arabic BERT for sentiment analysis.
- CAMeL-Lab Arabic BERT for Named Entity Recognition (NER).

## Sentiment Analysis
Each comment receives:
- A sentiment label.
- A confidence score.

## Named Entity Recognition
The system extracts:
- PER — Person
- LOC — Location
- ORG — Organization

## Outputs
- outputs/cleaned_comments.csv
- outputs/text_results.csv
- outputs/figures/sentiment_distribution.png

## Technologies
- Python
- Pandas
- PyTorch
- Transformers
- Matplotlib

## Execution
Run the text analysis using:

python src/text/sentiment_analysis.py