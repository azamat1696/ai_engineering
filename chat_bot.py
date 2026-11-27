# python3 -m pip install -U pylint
# pipenv install for environment setup
# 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
from email.mime import message

import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer
import time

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
        self.iteration = 0

    def bot(self, message):
        self.messages.append({"role": "user", "content": message})
        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=self.messages,
            stream=True,
        )

        response_text = ""
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end="", flush=True)
                    response_text += delta
                    time.sleep(0.09)  # Add a small delay to simulate streaming
                if chunk.usage:
                    self.total_tokens += chunk.usage.total_tokens
                    self.input_tokens += chunk.usage.prompt_tokens
                    self.output_tokens += chunk.usage.completion_tokens
        print()  # Print a newline after the response is complete
        self.messages.append({"role": "assistant", "content": response_text})
        # self.trim_messages()  # Trim messages if needed
        self.summarize_messages()  # Summarize messages if needed

    # context first aproach, trim messages to keep the context within a limit sliding window approach
    def trim_messages(self, max_number=4):
        if len(self.messages) < max_number:
            return
        system_messages = [m for m in self.messages if m["role"] == "system"]
        other_messages = [m for m in self.messages if m["role"] != "system"]
        trimmed_messages = other_messages[-max_number:]
        self.messages = [*system_messages, *trimmed_messages]

    # second approach, trim messages to keep the context within summary of previous messages, but this is not implemented yet

    def summarize_messages(self):
        if self.iteration % 5 != 0:
            return
        system_messges = [m for m in self.messages if m["role"] == "system"]
        other_messages = [m for m in self.messages if m["role"] != "system"]

        early_messages, last_messages = (
            other_messages[0:5], other_messages[5:])
        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=early_messages +
            [{"role": "system", "content": "Summarize the following messages in a concisely, keeping facts and decisions."}]
        )

        summarized_message = {
            'role': 'system',
            'content': f'''Summary of previous the five early messages: {response.choices[0].message.content}'''
        }
        self.messages = [*system_messges, summarized_message, *last_messages]
        print("Summarized was successful. The summary of the previous five messages is:",
              summarized_message['content'])

    def chat(self):
        print("Welcome to the Chat Bot!")
        encoding = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-7B-Instruct")
        while True:
            self.iteration += 1
            user_input = input(
                'Ask something: (type "q" to quit) ').strip().lower()
            if user_input == "q":
                print("Exiting the chat bot. Goodbye!")
                break
            token_count = len(encoding.encode(user_input))

            if token_count > 10:
                print(
                    f"Your input is too long ({token_count} tokens). Please limit your input to 10 tokens.")
                continue

            if self.total_tokens > 1024:
                print(
                    f"Total tokens used ({self.total_tokens}) exceeded the limit of 1024 tokens for today.")
                break
            self.bot(user_input)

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
