from transformers import pipeline

sentiment_pipeline = pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
        )

def analyze_sentiment(text: str) -> float:
    result = sentiment_pipeline(text)[0]

    return result["score"] if result["label"] == "POSITIVE" else -result["score"]
