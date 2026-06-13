# ChatGPT Clone

A set of three Streamlit apps that recreate a ChatGPT-style experience using
different AI providers:

| File | What it does | Provider | Key source |
|------|--------------|----------|------------|
| `app.py` | Multi-model chat clone | HuggingFace Router (OpenAI-compatible) | `HF_TOKEN` in `.env` |
| `gemini_app.py` | Chat clone | Google Gemini | API key entered in the sidebar |
| `image_app.py` | Text-to-image generator | HuggingFace Inference | `HF_TOKEN` in `.env` |

## Features

- **`app.py`** — pick from several models (Qwen, Llama 3.1, Mistral, GLM, DeepSeek,
  GPT-OSS 120B), adjust temperature and max tokens, keeps chat history, shows
  response time, and has a clear-chat button.
- **`gemini_app.py`** — same chat UI, powered by Gemini, with a short rolling
  memory of the last few turns. The Gemini key is entered at runtime in the sidebar.
- **`image_app.py`** — generate images from a text prompt with FLUX.1,
  Stable Diffusion XL, or HunyuanImage, and download the result as PNG.

## Setup

1. **Open the project folder**
   ```bash
   cd "C:\Users\Hp\Documents\UDEMY\ChatGPTclone"
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure keys** — copy the example env file and fill it in:
   ```bash
   cp .env.example .env
   ```
   Set `HF_TOKEN` (used by `app.py` and `image_app.py`). The Gemini app asks for
   its key in the sidebar, so no env var is needed for it.

## Run

Run whichever app you want:

```bash
streamlit run app.py          # multi-model chat (HuggingFace)
streamlit run gemini_app.py   # chat with Gemini
streamlit run image_app.py    # image generator
```

## Notes

- Never commit your real `.env` — it is excluded by `.gitignore`.
- Get a HuggingFace token at https://huggingface.co/settings/tokens
- Get a Gemini API key at https://aistudio.google.com/app/apikey
