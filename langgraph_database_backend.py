from langgraph.graph import StateGraph,START,END
from typing import TypedDict ,Annotated
from langchain_ollama import ChatOllama
from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
import sqlite3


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

