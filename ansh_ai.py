
import streamlit as st
from langgraph_backend import chatbot
from langchain_core.messages import HumanMessage, AIMessage
import uuid
import textwrap


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Ansh AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #0e1117;
    color: #e5e7eb;
}

/* Main container */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 5rem;
    max-width: 1050px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #151923;
    border-right: 1px solid #293244;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

/* Sidebar branding */
.sidebar-title {
    font-size: 25px;
    font-weight: 750;
    color: #f3f4f6;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    color: #8b95a7;
    font-size: 13px;
    margin-bottom: 25px;
}

/* Sidebar buttons */
[data-testid="stSidebar"] .stButton button {
    background-color: #1c2330;
    color: #dce3ed;
    border: 1px solid #30394a;
    border-radius: 10px;
    padding: 10px 13px;
    transition: 0.2s ease;
}

[data-testid="stSidebar"] .stButton button:hover {
    background-color: #293448;
    border-color: #64748b;
    color: white;
}

/* Main heading */
.main-heading {
    font-size: 32px;
    font-weight: 750;
    color: #f8fafc;
    margin-bottom: 5px;
}

.main-subheading {
    color: #929bad;
    font-size: 14px;
    margin-bottom: 25px;
}

/* Welcome screen */
.welcome-container {
    width: 100%;
    display: block;
    text-align: left !important;
    padding: 20px 10px;
    margin-top: 10px;
}

.welcome-icon {
    font-size: 40px;
    margin-bottom: 12px;
    text-align: left;
}

.welcome-title {
    color: #f8fafc;
    font-size: 29px;
    font-weight: 750;
    margin-bottom: 8px;
    text-align: left;
}

.welcome-description {
    color: #9ca3af;
    font-size: 15px;
    margin-top: 10px;
    text-align: left;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #171d29;
    border: 1px solid #293244;
    border-radius: 15px;
    padding: 15px 18px;
    margin-bottom: 15px;
}

/* Chat input */
[data-testid="stChatInput"] > div {
    background-color: #171d29;
    border: 1px solid #354052;
    border-radius: 16px;
}

[data-testid="stChatInput"] textarea {
    color: #f8fafc !important;
}

/* Headings */
h1, h2, h3 {
    color: #f8fafc !important;
}

/* Divider */
hr {
    border-color: #293244;
}

/* Footer */
.footer-text {
    text-align: center;
    color: #6b7280;
    font-size: 12px;
    padding-top: 25px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. UTILITY FUNCTIONS
# ==========================================

def generate_thread_id():
    return str(uuid.uuid4())


def generate_chat_title(user_input):

    title = user_input.strip().split('\n')[0]

    if len(title) > 35:
        title = title[:35].rsplit(' ', 1)[0] + "..."

    return title


def add_thread(thread_id):

    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'][thread_id] = "New Chat"


def reset_chat():

    thread_id = generate_thread_id()

    st.session_state['thread_id'] = thread_id
    st.session_state['message_history'] = []

    add_thread(thread_id)


def load_conversation(thread_id):

    state = chatbot.get_state(
        config={
            'configurable': {
                'thread_id': thread_id
            }
        }
    )

    return state.values.get('messages', [])


# ==========================================
# 4. SESSION STATE
# ==========================================

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = []

if 'thread_id' not in st.session_state:
    st.session_state['thread_id'] = generate_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = {}

# Handle old list-based chat_threads
elif isinstance(st.session_state['chat_threads'], list):

    old_threads = st.session_state['chat_threads']

    st.session_state['chat_threads'] = {
        thread_id: "New Chat"
        for thread_id in old_threads
    }

# Register current conversation
add_thread(st.session_state['thread_id'])


# ==========================================
# 5. SIDEBAR UI
# ==========================================

with st.sidebar:

    st.markdown("""
<div class="sidebar-title">✦ Ansh AI</div>
<div class="sidebar-subtitle">
Your personal AI workspace
</div>
""", unsafe_allow_html=True)

    # New conversation button
    if st.button(
        "＋ New Conversation",
        use_container_width=True
    ):

        reset_chat()
        st.rerun()

    st.divider()

    st.markdown("### Your Conversations")

    # Display chat history
    for thread_id, chat_title in reversed(
        list(st.session_state['chat_threads'].items())
    ):

        active = (
            thread_id == st.session_state['thread_id']
        )

        button_title = (
            f"●  {chat_title}"
            if active
            else f"   {chat_title}"
        )

        if st.button(
            button_title,
            key=f"chat_{thread_id}",
            use_container_width=True
        ):

            st.session_state['thread_id'] = thread_id

            try:

                messages = load_conversation(thread_id)

                temp_messages = []

                for msg in messages:

                    if isinstance(msg, HumanMessage):
                        role = 'user'

                    elif isinstance(msg, AIMessage):
                        role = 'assistant'

                    else:
                        continue

                    temp_messages.append({
                        'role': role,
                        'content': msg.content
                    })

                st.session_state['message_history'] = temp_messages

            except Exception as e:

                st.error(f"Unable to load conversation: {e}")

            st.rerun()

    st.divider()

    st.markdown(
        '<div class="footer-text">Powered by LangGraph & Streamlit</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 6. MAIN CHAT AREA
# ==========================================

st.markdown(
    '<div class="main-heading">Ansh AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subheading">'
    'A conversational AI powered by LangGraph'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# 7. WELCOME SCREEN
# ==========================================

if len(st.session_state['message_history']) == 0:

    welcome_html = """
<div class="welcome-container">
    <div class="welcome-icon">🤖</div>
    <div class="welcome-title">
        What can I help you with?
    </div>
    <div class="welcome-description">
        Ask questions, explore ideas, or start
        a new conversation.
    </div>
</div>
"""

    st.markdown(
        textwrap.dedent(welcome_html),
        unsafe_allow_html=True
    )


# ==========================================
# 8. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state['message_history']:

    avatar = (
        "🧑‍💻"
        if message['role'] == 'user'
        else "🤖"
    )

    with st.chat_message(
        message['role'],
        avatar=avatar
    ):

        st.markdown(message['content'])


# ==========================================
# 9. CHAT INPUT AND LANGGRAPH STREAMING
# ==========================================

user_input = st.chat_input("Message Ansh AI...")


if user_input:

    # Generate title from first user message
    if len(st.session_state['message_history']) == 0:

        thread_id = st.session_state['thread_id']

        st.session_state['chat_threads'][thread_id] = (
            generate_chat_title(user_input)
        )

    # Save user message
    st.session_state['message_history'].append({
        'role': 'user',
        'content': user_input
    })

    with st.chat_message('user', avatar="🧑‍💻"):
        st.markdown(user_input)

    # LangGraph configuration
    CONFIG = {
        'configurable': {
            'thread_id': st.session_state['thread_id']
        }
    }

    # Generate assistant response
    try:

        with st.chat_message('assistant', avatar="🤖"):

            ai_message = st.write_stream(

                chunk.content

                for chunk, metadata in chatbot.stream(
                    {
                        'messages': [
                            HumanMessage(content=user_input)
                        ]
                    },
                    config=CONFIG,
                    stream_mode='messages'
                )

                if isinstance(chunk.content, str)
                and chunk.content

            )

        # Save assistant response
        st.session_state['message_history'].append({
            'role': 'assistant',
            'content': ai_message
        })

    except Exception as e:

        st.error(f"Something went wrong: {e}")

    # Refresh sidebar and chat
    st.rerun()
