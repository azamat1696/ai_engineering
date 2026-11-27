import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


class SentimentAnalyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("GROQ_API_KEY"),
                             base_url="https://api.groq.com/openai/v1"
                             )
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
        self.messages.append({"role": "user", "content": text})
        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            temperature=0.1,
            messages=[
                *self.messages,
                {
                    "role": "user",
                    "content": text
                }
            ]
        )
        return response.choices[0].message.content


def main():
    analyzer = SentimentAnalyzer()
    text = input("Enter text for sentiment analysis: ")
    sentiment = analyzer.sentiment_analysis(text)
    print("Sentiment Analysis Result:")
    print(sentiment)


if __name__ == "__main__":
    main()
