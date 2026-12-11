# 🤖 Building a Stateful AI Chatbot with LangGraph & Streamlit

A hands-on project focused on building an interactive AI chatbot using **LangGraph for backend orchestration** and **Streamlit for frontend development**.

The project explores how to connect frontend and backend components, manage conversations, maintain chat history, and implement advanced chatbot functionalities.

Rather than building just a basic chatbot, the goal is to understand how modern conversational AI applications work internally.

## 🎯 Project Objectives

- Build an interactive chatbot frontend using Streamlit.
- Develop the chatbot backend using LangGraph.
- Connect frontend interactions with LangGraph execution.
- Implement conversation management and state persistence.
- Understand streaming responses and real-time interaction.
- Enable users to resume previously started conversations.

## 🛠️ Tech Stack

| Technology | Usage |
|---|---|
| Python | Core development |
| LangGraph | Backend workflow and orchestration |
| LangChain | LLM integration |
| Streamlit | Chatbot frontend and UI |
| LLMs | Conversational responses |
| Checkpointers | Conversation persistence |

## ✨ Features & Concepts

### 1. Frontend Development with Streamlit
- Building an interactive chatbot interface.
- Using Streamlit chat components.
- Managing user inputs and assistant responses.
- Creating a sidebar for conversation management.
- Displaying previous conversations.

### 2. Backend Development with LangGraph
- Creating chatbot workflows using StateGraph.
- Defining nodes and edges.
- Managing conversation state.
- Invoking LangGraph workflows from the frontend.
- Connecting LLMs with the chatbot backend.

### 3. Streaming Responses
- Understanding streaming in LangGraph.
- Generating responses incrementally.
- Displaying real-time responses in Streamlit.
- Exploring different streaming modes.

### 4. Chat Persistence & Resume Chat
- Understanding checkpointers.
- Working with thread IDs.
- Implementing conversation persistence.
- Saving and retrieving previous conversations.
- Resuming existing chat sessions.
- Maintaining conversation context across interactions.

### 5. Chat History Management
- Managing multiple conversation threads.
- Displaying previous conversations in the sidebar.
- Generating meaningful conversation titles instead of UUIDs.
- Switching between existing conversations.

## 🏗️ Application Architecture

```text
              USER
               |
               v
       STREAMLIT FRONTEND
       ┌──────────────────┐
       │   Chat Interface │
       │   User Input     │
       │   Chat History   │
       │   Sidebar        │
       └────────┬─────────┘
                |
                v
        LANGGRAPH BACKEND
       ┌──────────────────┐
       │   StateGraph     │
       │   Chatbot Nodes  │
       │   LLM Integration│
       │   State Updates  │
       └────────┬─────────┘
                |
                v
          CHECKPOINTER
       ┌──────────────────┐
       │  Thread ID       │
       │  Chat State      │
       │  Conversation    │
       │  Persistence     │
       └──────────────────┘
                |
                v
        RESPONSE TO USER
```

v
```

*The structure may evolve as the application grows.*

## 🚀 What I'm Learning

This project is helping me understand the engineering behind real-world AI applications, particularly:

- How frontend and backend communicate.
- How LangGraph manages conversational state.
- How thread IDs enable independent conversations.
- How checkpointing makes conversations resumable.
- How streaming improves chatbot user experience.
- How to design a ChatGPT-like conversational interface.

## 📌 Learning Resources

- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [LangGraph Persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [LangGraph Streaming](https://docs.langchain.com/oss/python/langgraph/streaming)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

**Learning by building. Understanding by implementing.**

*This project is a continuous exploration of LangGraph, Streamlit, and stateful conversational AI applications.*
