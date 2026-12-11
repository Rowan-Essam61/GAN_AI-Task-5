
import streamlit as st
from agent import run_agent

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="GenAI Chat & Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 GenAI Chat & Agent")
st.caption("Chat with a locally running AI model powered by Ollama.")

# --------------------------------
# 2. Initialize Conversation History
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# --------------------------------
# 3. Sidebar Settings
# --------------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    system_prompt = st.text_area(
        "System Prompt",
        value="You are a helpful AI assistant.",
        key="system_prompt"
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=0.7,
        step=0.1
    )

    max_tokens = st.number_input(
        "Maximum Tokens",
        min_value=50,
        max_value=4000,
        value=500,
        step=50
    )

    st.divider()

    if st.button("🆕 New Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# --------------------------------
# 4. Display Conversation History
# --------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# --------------------------------
# 5. Receive User Input
# --------------------------------

user_input = st.chat_input("Ask me anything...")

if user_input:

    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                answer = run_agent(
                    messages=st.session_state.messages,
                    system_prompt=system_prompt,
                    temperature=temperature,
                    max_tokens=max_tokens
                )

                st.write(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:

                st.error(f"Something went wrong: {e}")
