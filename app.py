# ------------------ IMPORTS ------------------
import streamlit as st
from streamlit_chat import message
from openai import OpenAI
import os
from dotenv import load_dotenv
import time

# ------------------ LOAD ENV ------------------
load_dotenv()

# ------------------ PAGE CONFIG (MUST BE FIRST STREAMLIT COMMAND) ------------------
st.set_page_config(page_title="ChatGPT Clone", page_icon="🤖")

# ------------------ SESSION STATE ------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "selected_model" not in st.session_state:
    st.session_state.selected_model = None

# ------------------ PAGE TITLE ------------------
st.markdown(
    "<h1 style='text-align:center;'>How can I assist you?</h1>",
    unsafe_allow_html=True
)

# ------------------ SIDEBAR ------------------
st.sidebar.title("😎 Settings")

# Clear chat button
if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []

# ------------------ MODEL SELECTION ------------------
MODEL_OPTIONS = {
    "Qwen 2.5 (7B) - Fast": "Qwen/Qwen2.5-7B-Instruct:together",
    "Llama 3.1 (8B)": "meta-llama/Llama-3.1-8B-Instruct:novita",
    "Mistral 7B": "mistralai/Mistral-7B-Instruct-v0.2:together",
    "GLM 4.7 Flash": "zai-org/GLM-4.7-Flash:novita",
    "DeepSeek R1 (32B)": "deepseek-ai/DeepSeek-R1-Distill-Qwen-32B:nscale",
    "DeepSeek V4 Pro": "deepseek-ai/DeepSeek-V4-Pro:novita",
    "GPT-OSS 120B": "openai/gpt-oss-120b:groq"
}

selected_model_name = st.sidebar.selectbox(
    "🤖 Choose Model",
    list(MODEL_OPTIONS.keys())
)

st.session_state.selected_model = MODEL_OPTIONS[selected_model_name]

# ------------------ MODEL SETTINGS ------------------
temperature = st.sidebar.slider("🌡 Temperature", 0.0, 1.5, 0.7)
max_tokens = st.sidebar.slider("📏 Max Tokens", 100, 2000, 800)

# ------------------ RESPONSE FUNCTION ------------------
def get_response(user_input: str) -> str:

    hf_token = os.getenv("HF_TOKEN")

    if not hf_token:
        return "⚠️ Please set HF_TOKEN in your .env file"

    client = OpenAI(
        base_url="https://router.huggingface.co/v1",
        api_key=hf_token,
    )

    # Build conversation history
    chat_history = [
        {"role": "system", "content": "You are a helpful AI assistant."}
    ]

    for i, msg in enumerate(st.session_state.messages):
        role = "user" if i % 2 == 0 else "assistant"
        chat_history.append({"role": role, "content": msg})

    chat_history.append({"role": "user", "content": user_input})

    try:
        start_time = time.time()

        completion = client.chat.completions.create(
            model=st.session_state.selected_model,
            messages=chat_history,
            max_tokens=max_tokens,
            temperature=temperature,
        )

        end_time = time.time()
        response_time = round(end_time - start_time, 2)

        st.sidebar.success(f"⚡ Response time: {response_time}s")

        return completion.choices[0].message.content

    except Exception as e:
        return f"⚠️ HF Router Error: {str(e)}"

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
