import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_core.prompts import MessagesPlaceholder, PromptTemplate, ChatPromptTemplate
from pydantic import BaseModel, Field, ValidationError


dotenv.load_dotenv()


class User(BaseModel):
    name: str = Field(description="The name of the user",
                      min_length=1, max_length=50)
    age: int = Field(description="The age of the user", ge=0, le=120)
    companies: list[str] = Field(
        description="The companies the user has worked for", min_items=1)
    net_worth: float = Field(description="The net worth of the user", ge=0.0)


class Agent:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.1,
        )

    def chat(self):
        """
        template = '''Dear {user_name}
        Apologizing for the bad experience, we will set an appointment to
        further discuss your problem.

        Sincerely,
        {brand_name}
        '''
        propmt = PromptTemplate(
            input_variables=["user_name", "brand_name"],
            template=template,
        )
        response = propmt.format(user_name="John Doe", brand_name="ACME Inc.")

        print("Prompt:", response)
        """
        """history = [
            HumanMessage(content="I am tired"),
            AIMessage(content=">>>Ich bin müde<<<"),
            HumanMessage(content="I hate you"),
            AIMessage(content=">>>Ich hasse dich<<<"),
        ]

        prompt = ChatPromptTemplate.from_messages(
            [
                ('system', 'you are a translator from {origin} to {to}'),
                # place holder for conversation history
                MessagesPlaceholder(variable_name="conversation_history"),
                ('human', '{input}'),
            ]
        )
        """
        """
        messages = prompt.format_messages(
            origin="English",
            to="German",
            input="Hello, how are you?",
        )
        """
        """
          chain = prompt | self.llm

            response = chain.invoke({
                'origin': 'English',
                'to': 'German',
                'input': 'Hello, how are you?',
                'conversation_history': history
            })
            print("Response:", response.content)
        """
        structured_llm = self.llm.with_structured_output(
            User, method="json_schema")
        response = structured_llm.invoke('Elon Reeve Musk (/ˈiːlɒn/ ⓘ EE-lon; born June 28, 1971) is an industrialist. He is the chief executive officer (CEO) and largest shareholder of Tesla and SpaceX and has been the wealthiest person in the world since 2025, briefly becoming the only trillionaire (in terms of US dollars) in June 2026; as of November 2026, Forbes estimates his net worth to be $849.7 billion.')
        print("Response:", response)


def main():
    agent = Agent()
    agent.chat()


if __name__ == "__main__":
    main()
