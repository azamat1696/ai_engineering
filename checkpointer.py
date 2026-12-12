import os
import dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
# from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.postgres import PostgresSaver
import uuid
import re
dotenv.load_dotenv()


class SessionManager:
    def __init__(self, llm: ChatGroq):
        self.llm = llm
        self.sessions: list[dict] = []
        self.active_index: int | None = None

    def create_session(self) -> dict:
        session_id = str(uuid.uuid4())
        session = {
            "id": session_id,
            "title": f"Yeni Oturum ({session_id[:8]})",
            "titled": False,
        }
        self.sessions.append(session)
        self.active_index = len(self.sessions) - 1
        return session

    @property
    def current(self) -> dict:
        if self.active_index is None or not self.sessions:
            return self.create_session()
        return self.sessions[self.active_index]

    def generate_title_from_query(self, query: str) -> str:
        prompt = (
            "Aşağıdaki kullanıcı mesajının konusunu özetleyen en fazla 3-4 kelimelik "
            "kısa bir oturum başlığı üret. Noktalama işareti veya tırnak kullanma, "
            "sadece başlığı yaz.\n\n"
            f"Mesaj: {query}"
        )
        res = self.llm.invoke([HumanMessage(content=prompt)])
        raw_title = (res.content or "").strip()
        cleaned = re.sub(r"[\"'.!?]+$", "", raw_title).strip()
        return cleaned[:50] if cleaned else f"Sohbet ({self.current['id'][:8]})"

    def maybe_set_title(self, query: str) -> None:
        session = self.current
        if not session["titled"]:
            session["title"] = self.generate_title_from_query(query)
            session["titled"] = True

    def list_sessions(self) -> None:
        if not self.sessions:
            print("Henüz açık oturum yok.")
            return
        print("\n--- Açık Oturumlar ---")
        for idx, s in enumerate(self.sessions):
            marker = "👉" if idx == self.active_index else "  "
            print(f"{marker} [{idx + 1}] {s['title']} | UUID: {s['id']}")
        print("----------------------\n")

    def switch_session(self) -> None:
        if len(self.sessions) <= 1:
            print("Geçiş yapılacak başka oturum yok. Yeni açmak için 'new' yaz.")
            return
        self.list_sessions()
        choice = input("Geçmek istediğin oturum numarasını gir: ").strip()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(self.sessions):
                self.active_index = idx
                s = self.current
                print(f"Aktif oturum değişti -> {s['title']} ({s['id']})")
                return
        print("Geçersiz seçim.")


class Agent:
    def __init__(self, checkpointer):
        self.llm = ChatGroq(
            model="openai/gpt-oss-20b",
            temperature=0.5,
        )
        self.session_manager = SessionManager(self.llm)

        self.agent = create_agent(
            model=self.llm,
            tools=[],
            system_prompt="You are a helpful assistant. Your name is Azamat_bot. "
            "Introduce yourself as Azamat_bot and provide helpful responses to user queries."
            " Give short and concise answers. If you don't know the answer, say 'I don't know' instead of making up an answer.",
            checkpointer=checkpointer,
        )

    def chat(self):
        first_session = self.session_manager.create_session()
        print(
            f"İlk oturum açıldı: {first_session['title']} | UUID: {first_session['id']}")
        print("Komutlar: 'new' (yeni session), 'ch' (session değiştir), 'ls' (listele), 'exit' (çıkış)\n")

        while True:
            cur = self.session_manager.current
            user_input = input(
                f"User [{cur['title']} | {cur['id'][:8]}] >>>>>>>: ").strip()
            if not user_input:
                continue

            cmd = user_input.lower()
            if cmd in ["exit", "quit", "q"]:
                print("Exiting the chat.")
                break
            if cmd == "new":
                s = self.session_manager.create_session()
                print(f"Yeni oturum açıldı: {s['title']} | UUID: {s['id']}")
                continue
            if cmd == "ch":
                self.session_manager.switch_session()
                continue
            if cmd == "ls":
                self.session_manager.list_sessions()
                continue

            # İlk mesajda oturum ismini sorulan konuyla eşleştir
            self.session_manager.maybe_set_title(user_input)
            cur = self.session_manager.current

            config = {
                "configurable": {
                    "thread_id": cur["id"]
                }
            }

            response = self.agent.invoke(
                {"messages": [HumanMessage(content=user_input)]},
                config=config,
            )

            print(f"AI [{cur['title']}]: {response['messages'][-1].content}\n")

        # Çıkışta tüm oturumların geçmişini UUID üzerinden çekme örneği
        for s in self.session_manager.sessions:
            config_history = {"configurable": {"thread_id": s["id"]}}
            state = self.agent.get_state(config_history)
            msg_count = len(state.values.get("messages", []))
            print(f"Session '{s['title']}' ({s['id']}) -> {msg_count} mesaj")


def main():
    db_url = os.environ['DATABASE_URL']
    with PostgresSaver.from_conn_string(db_url) as checkpointer:
        checkpointer.setup()
        agent = Agent(checkpointer)
        agent.chat()


if __name__ == "__main__":
    main()
