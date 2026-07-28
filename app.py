# Rule Based AI Chatbot - Streamlit UI (Sky Blue Theme)
# ________________________________________________________

import streamlit as st
import datetime

# ------------------------------------------------------------------
# Page config
# ------------------------------------------------------------------
st.set_page_config(page_title="AI ChatBot", page_icon="🤖", layout="centered")

# ------------------------------------------------------------------
# Sky blue custom CSS
# ------------------------------------------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #E6F7FF 0%, #CFF3FF 100%);
}
.chat-title {
    text-align: center;
    color: #0277BD;
    font-size: 2.3rem;
    font-weight: 800;
    margin-bottom: 0px;
}
.chat-subtitle {
    text-align: center;
    color: #01579B;
    font-size: 1rem;
    margin-bottom: 20px;
}
.stChatMessage {
    border-radius: 14px !important;
}
[data-testid="stChatMessageContent"] {
    border-radius: 14px;
}
div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarUser"]) {
    background-color: #B3E5FC;
}
div[data-testid="stChatMessage"]:has(div[data-testid="stChatMessageAvatarAssistant"]) {
    background-color: #E1F5FE;
}
section[data-testid="stSidebar"] {
    background-color: #B3E5FC;
}
.stChatInputContainer {
    border: 2px solid #4FC3F7 !important;
}
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# Chatbot "brain" - responses dictionary
# ------------------------------------------------------------------
responses = {
    "hello": "Hi, welcome. How can I help you?",
    "hi": "Hello! 👋 How can I help you today?",
    "how are you": "I am very fine. Thank you 😊",
    "who are you": "I am ChatBot, an AI assistant created by Suhani. 😊",
    "motivate me": "Keep going. Every bug in your project makes you a better developer 💪",
    "how many colors are in a rainbow": "There are 7 colors in a rainbow. 🌈",
    "functions kya hota h": "Functions ek reusable block of code hota hai jo ek specific task perform karta hai.",
    "what is python": "Python is a simple and powerful programming language used to create websites, apps, games, and AI.",
    "what is your name": "My name is AI ChatBot 😊",
    "ok": "😊 Great! If you have another question, feel free to ask.",
    "nice": "Thank you! 😊 I'm glad you think so.",
    "bye": "Goodbye! 👋 Have a great day.",
}


def get_greeting(name: str) -> str:
    hour = datetime.datetime.now().hour
    if 5 <= hour <= 11:
        greeting = "Good Morning"
    elif 11 < hour <= 17:
        greeting = "Good Afternoon"
    elif 17 < hour <= 20:
        greeting = "Good Evening"
    else:
        greeting = "Good Night"
    return f"{greeting}, {name}! 👋 Namaste! Welcome to your AI ChatBot. Ask me a basic question, or type 'bye' to end our chat."


def get_bot_response(user_question: str) -> str:
    user_question = user_question.lower().strip("?!. ")
    for key in responses:
        if key in user_question:
            return responses[key]
    return "I am not able to tell that yet. Main jaldi hi ye sikh lunga! 🙂"


# ------------------------------------------------------------------
# Session state setup
# ------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []
if "name" not in st.session_state:
    st.session_state.name = None
if "chat_ended" not in st.session_state:
    st.session_state.chat_ended = False

# ------------------------------------------------------------------
# Header
# ------------------------------------------------------------------
st.markdown('<p class="chat-title">🤖 AI ChatBot</p>', unsafe_allow_html=True)
st.markdown('<p class="chat-subtitle">Your friendly rule-based assistant</p>', unsafe_allow_html=True)

# ------------------------------------------------------------------
# Step 1: Ask for name first (only once)
# ------------------------------------------------------------------
if st.session_state.name is None:
    with st.form("name_form", clear_on_submit=False):
        name_input = st.text_input("Hi 👋, Enter your name to begin:")
        submitted = st.form_submit_button("Start Chat")
        if submitted and name_input.strip():
            st.session_state.name = name_input.strip()
            greeting = get_greeting(st.session_state.name)
            st.session_state.messages.append({"role": "assistant", "content": greeting})
            st.rerun()
else:
    # --------------------------------------------------------------
    # Show chat history
    # --------------------------------------------------------------
    for msg in st.session_state.messages:
        avatar = "🧑" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

    # --------------------------------------------------------------
    # Chat input
    # --------------------------------------------------------------
    if not st.session_state.chat_ended:
        user_input = st.chat_input("Please ask your question...")
        if user_input:
            st.session_state.messages.append({"role": "user", "content": user_input})
            reply = get_bot_response(user_input)
            st.session_state.messages.append({"role": "assistant", "content": reply})

            if "bye" in user_input.lower():
                st.session_state.chat_ended = True

            st.rerun()
    else:
        st.info("Chat ended. Refresh the page to start a new conversation. 👋")

    # --------------------------------------------------------------
    # Sidebar controls
    # --------------------------------------------------------------
    with st.sidebar:
        st.header("⚙️ Options")
        st.write(f"**User:** {st.session_state.name}")
        if st.button("🔄 Restart Chat"):
            st.session_state.messages = []
            st.session_state.name = None
            st.session_state.chat_ended = False
            st.rerun()















    












