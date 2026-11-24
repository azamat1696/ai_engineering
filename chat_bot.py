# python3 -m pip install -U pylint
# pipenv install for environment setup
# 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
from email.mime import message

import dotenv
import os
from openai import OpenAI
import tiktoken

dotenv.load_dotenv()

# print("GROQ_API_KEY:", os.getenv("GROQ_API_KEY"))
'''
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY"),

)

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant. Your name is Azamat_bot."
        "Introduce yourself as Azamat_bot and provide helpful responses to user queries. Give shot and concise answers. "
        "If you don't know the answer, say 'I don't know' instead of making up an answer."
    }
]

total_tokens = 0
'''


class ChatBot:
    def __init__(self):
        self.client = OpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=os.getenv("GROQ_API_KEY"),

        )

        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant. Your name is Azamat_bot."
                "Introduce yourself as Azamat_bot and provide helpful responses to user queries. Give shot and concise answers. "
                "If you don't know the answer, say 'I don't know' instead of making up an answer."
            }
        ]

        self.total_tokens = 0
        self.input_tokens = 0
        self.output_tokens = 0

    def bot(self, message):
        self.messages.append({"role": "user", "content": message})
        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages
        )
        response_message = response.choices[0].message.content
        self.messages.append(
            {"role": "assistant", "content": response_message})
        self.total_tokens += response.usage.total_tokens
        self.input_tokens += response.usage.prompt_tokens
        self.output_tokens += response.usage.completion_tokens
        return response_message

    def chat(self):
        print("Welcome to the Chat Bot!")
        encoding = tiktoken.get_encoding("cl100k_base")
        while True:
            user_input = input(
                'Ask something: (type "q" to quit) ').strip().lower()
            if user_input == "q":
                print("Exiting the chat bot. Goodbye!")
                break
            encoded_input = encoding.encode(user_input)
            print(f"Input tokens used: {len(encoded_input)}")
            bot_response = self.bot(user_input)
            print(bot_response)

    def report(self):
        for message in self.messages:
            print(message)

        print(f"Total tokens used: {self.total_tokens}")
        print(f"Input tokens used: {self.input_tokens}")
        print(f"Output tokens used: {self.output_tokens}")
        print(f'${self.input_tokens*0.005 + self.output_tokens*0.008 / 1000000:.6f} spent on this chat bot session.')


def main():
    chat_bot = ChatBot()
    chat_bot.chat()
    chat_bot.report()


if __name__ == "__main__":
    main()
