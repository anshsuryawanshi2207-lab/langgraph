from langgraph.graph import StateGraph,START,END
from typing import TypedDict ,Annotated
from langchain_ollama import ChatOllama
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
import sqlite3
from dotenv import load_dotenv

load_dotenv()

import os

print("Tracing:", os.getenv("LANGSMITH_TRACING"))
print("API Key Loaded:", bool(os.getenv("LANGSMITH_API_KEY")))
print("Project:", os.getenv("LANGSMITH_PROJECT"))


llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0.7
)

class Chatstate(TypedDict):
    messages:Annotated[list[BaseMessage],add_messages]


def chat_node(state:Chatstate):
    message=state['messages']
    response=llm.invoke(message)
    return{
        'messages':[response]
    }

conn=sqlite3.connect(database='chatbot.db',check_same_thread=False)

checkpointer=SqliteSaver(conn=conn)

graph=StateGraph(Chatstate)
graph.add_node('chat_node',chat_node)
graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot=graph.compile(checkpointer=checkpointer)

def retrieve_all_threads():
    all_threads=set()
    for checkpoint in checkpointer.list(None):
        all_threads.add(checkpoint.config['configurable']['thread_id'])

    return list(all_threads)
# ==========================================
# 8. LOAD A PARTICULAR CONVERSATION
# ==========================================

def retrieve_conversation(thread_id: str):

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    state = chatbot.get_state(config)

    if state and state.values:

        return state.values.get("messages", [])

    return []


# ==========================================
# 9. DELETE A PARTICULAR CONVERSATION
# ==========================================

def delete_thread(thread_id: str):

    with conn:

        conn.execute(
            "DELETE FROM checkpoints WHERE thread_id = ?",
            (thread_id,)
        )

        conn.execute(
            "DELETE FROM writes WHERE thread_id = ?",
            (thread_id,)
        )


# ==========================================
# 10. DELETE ALL CONVERSATIONS
# ==========================================

def delete_all_threads():

    with conn:

        conn.execute(
            "DELETE FROM checkpoints"
        )

        conn.execute(
            "DELETE FROM writes"
        )


# ==========================================
# 11. CLOSE DATABASE CONNECTION
# ==========================================

def close_connection():

    conn.close()


