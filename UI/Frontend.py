import json
import os
import streamlit as st
from agents.model import ai_model

# 1. Page Configuration (Must be the very first Streamlit command)
st.set_page_config(
    page_title="Project-X | Personal AI",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="expanded",
)

# 2. Custom CSS for cleaner spacing and modern chat bubbles
st.markdown(
    """
    <style>
        /* Reduce excess top whitespace */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 5rem;
        }
        /* Subtle rounded borders on chat messages */
        [data-testid="stChatMessage"] {
            border-radius: 14px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            border: 1px solid rgba(128, 128, 128, 0.15);
        }
        /* Hide default Streamlit deploy button & footer for a cleaner app feel */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. File Storage Setup
chat_dir = r"C:\Users\Krish\Downloads\Project-X\Chat_Data"
os.makedirs(chat_dir, exist_ok=True)
chat_file_path = os.path.join(chat_dir, "chat_history.json")


def load_chat_history() -> list:
    if os.path.exists(chat_file_path):
        try:
            with open(chat_file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_chat_history(messages: list) -> None:
    with open(chat_file_path, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=4)


# Initialize session state from saved JSON on startup
if "messages" not in st.session_state:
    st.session_state.messages = load_chat_history()

# 4. Sidebar Controls & Status
with st.sidebar:
    st.title("✨ Project-X")
    st.caption("Your Personalized AI Assistant")
    st.divider()

    # Model Status Badge
    st.subheader("System Status")
    st.success("● Active Model: `llama3.2:3b` (Ollama)")

    st.divider()
    st.subheader("Chat Controls")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.messages = []
            save_chat_history([])
            st.rerun()

    with col2:
        st.download_button(
            label="📥 Export",
            data=json.dumps(st.session_state.messages, indent=4),
            file_name="chat_history.json",
            mime="application/json",
            use_container_width=True,
            disabled=len(st.session_state.messages) == 0,
        )

    st.divider()
    st.caption(f"Messages in session: **{len(st.session_state.messages)}**")

# 5. Main Header & Empty-State Starter Cards
if not st.session_state.messages:
    st.markdown("## Welcome back 👋")
    st.markdown(
        "I'm your personalized AI assistant. Ask me anything, upload files, or pick a quick prompt below to start:"
    )

    starter_cols = st.columns(3)
    starters = [
        ("💡 Brainstorm", "Give me 5 creative project ideas using Python and AI."),
        ("📝 Summarize", "Help me summarize and organize my notes clearly."),
        ("🛠️ Debug Code", "Review a Python snippet and suggest optimizations."),
    ]

    for col, (title, starter_prompt) in zip(starter_cols, starters):
        with col:
            if st.button(title, use_container_width=True):
                st.session_state.pending_prompt = starter_prompt
                st.rerun()
else:
    st.markdown("### ✨ Project-X Assistant")

# 6. Render Conversation History
for message in st.session_state.messages:
    avatar = "🧑‍💻" if message["role"] == "user" else "✨"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

# 7. Handle New Input (from Chat Box OR Starter Buttons)
user_input = st.chat_input(
    "Ask your AI anything...", accept_file="multiple", accept_audio=True
)

# Check if a starter button was clicked
active_text = None
attached_files = []

if "pending_prompt" in st.session_state:
    active_text = st.session_state.pop("pending_prompt")
elif user_input:
    active_text = user_input.text
    attached_files = user_input.files or []

if active_text:
    # Display & save user message
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(active_text)
        if attached_files:
            file_names = ", ".join(f.name for f in attached_files)
            st.caption(f"📎 Attached: {file_names}")

    st.session_state.messages.append({"role": "user", "content": active_text})

    # Generate & display AI response with loading indicator
    with st.chat_message("assistant", avatar="✨"):
        with st.spinner("Thinking..."):
            try:
                ai_response = ai_model(active_text)
            except Exception as e:
                ai_response = f"⚠️ **Model Error:** Could not generate a response. (`{e}`)"
        st.markdown(ai_response)

    st.session_state.messages.append({"role": "assistant", "content": ai_response})
    save_chat_history(st.session_state.messages)