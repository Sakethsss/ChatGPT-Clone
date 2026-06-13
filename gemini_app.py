import streamlit as st
from streamlit_chat import message
import google.generativeai as genai

# ------------------ CONFIG ------------------
MODEL_NAME = "gemini-3.5-flash"
MAX_TURNS = 6  # memory limit

# ------------------ SESSION STATE ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "GEMINI_API_KEY" not in st.session_state:
    st.session_state.GEMINI_API_KEY = ""

# ------------------ PAGE SETUP ------------------
st.set_page_config(page_title="ChatGPT Clone (Gemini)", page_icon="🤖")

st.markdown(
    "<h1 style='text-align:center;'>How can I assist you?</h1>",
    unsafe_allow_html=True
)

# ------------------ SIDEBAR ------------------
st.sidebar.title("😎 Settings")

st.session_state.GEMINI_API_KEY = st.sidebar.text_input(
    "Enter your Gemini API key",
    type="password"
)

if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []

# ------------------ GEMINI RESPONSE ------------------
def get_response(user_input: str) -> str:
    if not st.session_state.GEMINI_API_KEY:
        return "⚠️ Please enter your Gemini API key in the sidebar."

    try:
        genai.configure(api_key=st.session_state.GEMINI_API_KEY)
        model = genai.GenerativeModel(MODEL_NAME)

        # Limit conversation memory
        recent_messages = st.session_state.messages[-MAX_TURNS:]
        conversation = ""

        for i, msg in enumerate(recent_messages):
            role = "User" if i % 2 == 0 else "Assistant"
            conversation += f"{role}: {msg}\n"

        prompt = f"""
You are a helpful AI assistant.

Conversation so far:
{conversation}

User: {user_input}
Assistant:
"""

        response = model.generate_content(prompt)
        return response.text.strip()

    except Exception as e:
        return f"⚠️ Gemini API Error: {str(e)}"

# ------------------ UI CONTAINERS ------------------
response_container = st.container()
input_container = st.container()

# ------------------ INPUT FORM ------------------
with input_container:
    with st.form(key="chat_form", clear_on_submit=True):
        user_input = st.text_area(
            "Your question goes here:",
            height=100
        )
        submit_button = st.form_submit_button("Send")

        if submit_button and user_input:
            st.session_state.messages.append(user_input)
            ai_response = get_response(user_input)
            st.session_state.messages.append(ai_response)

# ------------------ DISPLAY CHAT ------------------
with response_container:
    for i, msg in enumerate(st.session_state.messages):
        if i % 2 == 0:
            message(msg, is_user=True, key=f"user_{i}")
        else:
            message(msg, key=f"ai_{i}")
