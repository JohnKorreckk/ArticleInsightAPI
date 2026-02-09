from sentiment import analyze_sentiment

class Analyzer:
    def __init__(self):
        self.sentiment = 0.0
        self.length = 0

    def get_metrics(self, text, metrics):
        results = {}
        if "sentiment" in metrics:
            results["sentiment"] = self.calculate_sentiment(text)
        if "length" in metrics:
            results["length"] = self.calculate_length(text)
        return results

    def calculate_length(self, text):
        return len(text)

    def calculate_sentiment(self, text):
        return analyze_sentiment(text)
