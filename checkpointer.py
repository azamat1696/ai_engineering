import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
# from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver
import uuid
from langchain.agents.middleware import SummarizationMiddleware, HumanInTheLoopMiddleware,
dotenv.load_dotenv()


class Agent:
    def __init__(self, checkpointer):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            system_prompt="You are a helpful assistant. Your name is Azamat_bot. "
            "Introduce yourself as Azamat_bot and provide helpful responses to user queries."
            " Give short and concise answers. If you don't know the answer, say 'I don't know' instead of making up an answer.",
            checkpointer=checkpointer,
            middleware=[SummarizationMiddleware(
                model=self.llm,
                trigger=("tokens", 4),
                keep=("messages", 2)
            )]
        )

    def chat(self):
        active_session = 'session_8'
        # print(str(uuid.uuid4()))

        while True:
            user_input = input(f"User >>>>>>>({active_session}): ").strip()
            if user_input.lower() in ["exit", "quit", "q"]:
                print("Exiting the chat.")
                break
            if user_input == "ch":
                print("Active session:", active_session)
                active_session = 'session_2' if active_session == 'session_1' else 'session_1'
                print("Switched to session:", active_session)
                continue

            config = {
                'configurable': {
                    'thread_id': active_session
                }
            }

            response = self.agent.invoke({
                "messages": [HumanMessage(content=user_input)]
            }, config=config)

            print(f"AI ({active_session}): {response['messages'][-1].content}")
            config_history = {
                "configurable": {
                    "thread_id": active_session
                }
            }
            state = self.agent.get_state(config_history)
            print(f"\n--- State ({active_session}) ---")
            for msg in state.values.get("messages", []):
                print(type(msg).__name__, "->", msg.content[:120])


def main():
    db_url = os.environ['DATABASE_URL']
    with PostgresSaver.from_conn_string(db_url) as checkpointer:
        checkpointer.setup()
        agent = Agent(checkpointer)
        agent.chat()


if __name__ == "__main__":
    main()
