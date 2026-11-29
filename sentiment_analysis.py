import dotenv
import os
from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()


class SentimentAnalyzer:
    def __init__(self):
        self.classifier = pipeline(
            "zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")

        self.messages = [
            {
                "role": "system",
                "content": "Classify the sentiment of the given text as "
                "positive, negative, or neutral."
            },
            {
                "role": "user",
                "content": "I love this product! It's amazing."
            },
            {
                "role": "assistant",
                "content": "Sentiment: Positive"
            },
            {
                "role": "user",
                "content": "This is the worst experience I've ever had."
            },
            {
                "role": "assistant",
                "content": "Sentiment: Negative"
            },
            {
                "role": "user",
                "content": "The movie was okay, not great but not terrible either."
            },
            {
                "role": "assistant",
                "content": "Sentiment: Neutral"
            }
        ]

    def sentiment_analysis(self, text):
        labels = ["positive", "negative", "neutral"]
        result = self.classifier(text, candidate_labels=labels)
        return result


def main():
    analyzer = SentimentAnalyzer()
    text = input("Enter text for sentiment analysis: ")
    sentiment = analyzer.sentiment_analysis(text)
    print("Sentiment Analysis Result:")
    print(sentiment)


if __name__ == "__main__":
    main()
