# ------------------ IMPORTS ------------------
import streamlit as st
from huggingface_hub import InferenceClient
from dotenv import load_dotenv
import os
from PIL import Image
import io

# ------------------ LOAD ENV ------------------
load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

# ------------------ PAGE CONFIG ------------------
st.set_page_config(page_title="HF Image Generator", page_icon="🎨")

st.title("🎨 AI Image Generator")
st.write("Generate images using Hugging Face models")

# ------------------ SIDEBAR ------------------
st.sidebar.header("⚙️ Settings")

model_choice = st.sidebar.selectbox(
    "Select Model",
    [
        "black-forest-labs/FLUX.1-dev",
        "stabilityai/stable-diffusion-xl-base-1.0",
        "tencent/HunyuanImage-3.0-Instruct"
    ]
)

# ------------------ PROMPT INPUT ------------------
prompt = st.text_area("Enter your prompt", height=100)

# ------------------ GENERATE BUTTON ------------------
if st.button("Generate Image"):

    if not HF_TOKEN:
        st.error("Please set HF_TOKEN in your .env file")
    elif not prompt:
        st.warning("Enter a prompt first.")
    else:
        with st.spinner("Generating image..."):

            client = InferenceClient(
                provider="fal-ai",  # You can change provider if needed
                api_key=HF_TOKEN,
            )

            try:
                image = client.text_to_image(
                    prompt=prompt,
                    model=model_choice,
                )

                st.image(image, caption="Generated Image", use_column_width=True)

                # Optional: Download button
                img_bytes = io.BytesIO()
                image.save(img_bytes, format="PNG")
                st.download_button(
                    label="Download Image",
                    data=img_bytes.getvalue(),
                    file_name="generated.png",
                    mime="image/png"
                )

            except Exception as e:
                st.error(f"Error: {e}")
