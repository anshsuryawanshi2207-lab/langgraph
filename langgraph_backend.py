from langgraph.graph import StateGraph,START,END
from typing import TypedDict ,Annotated
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage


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

checkpointer=InMemorySaver()

graph=StateGraph(Chatstate)
graph.add_node('chat_node',chat_node)
graph.add_edge(START,'chat_node')
graph.add_edge('chat_node',END)

chatbot=graph.compile(checkpointer=checkpointer)

