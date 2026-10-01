# Gemma Chatbot

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-chat-red)
![Transformers](https://img.shields.io/badge/🤗_Transformers-Gemma--4-yellow)
![License](https://img.shields.io/badge/License-None-lightgrey)

A Streamlit-powered chat interface for Google's Gemma-4 vision-language model (`google/gemma-4-E4B`) via Hugging Face Transformers.

## Features

- Real-time chat interface built with Streamlit (`st.chat_input` / `st.chat_message`)
- Integrates Google's Gemma-4 model (`google/gemma-4-E4B`) via `AutoProcessor` + `AutoModelForImageTextToText`
- Session history management (`st.session_state.messages`, seeded with a Gemma greeting)
- Cached model load (`@st.cache_resource`) with a CPU loading spinner
- Sidebar with model name, device (CPU), and one-click **Clear Chat** reset
- CPU-based inference — no GPU required (first load may take a few minutes)

## Prerequisites

- Python 3.10+
- Hugging Face account and access token (model is gated — request access to `google/gemma-4-E4B` first)

## Installation

```bash
uv sync
```

Or with pip:

```bash
pip install streamlit transformers accelerate torch sentencepiece tokenizers
```

## Configuration

Set your Hugging Face token:

```bash
export HF_TOKEN="your_huggingface_token"
```

Get your token at: https://huggingface.co/settings/tokens

The app stops with an error banner if `HF_TOKEN` is not set.

## Running

```bash
streamlit run app.py
```

The app will open at http://localhost:8501

## Usage

1. Enter your message in the chat input
2. Wait for model response (first load may take a few minutes on CPU — up to 512 new tokens per reply)
3. Use "Clear Chat" in sidebar to reset conversation

### Examples

- **Basic chat:** `Ask me anything...` → e.g. "Explain photosynthesis in one paragraph."
- **Reset:** sidebar → **Clear Chat** restores the initial `"Hello! I'm Gemma. How can I help you?"` message.
- **Scripting the pipeline:** the same processor/model calls work outside Streamlit:

```python
inputs = processor(text=prompt, images=None, return_tensors="pt")
outputs = model.generate(**inputs, max_new_tokens=512)
print(processor.batch_decode(outputs, skip_special_tokens=True)[0])
```

## Project Structure

```text
Streamlit-chat-app-with-Gemma-4-using-transformer/
├── app.py            # Main Streamlit application (config, load_model, chat loop, sidebar)
├── pyproject.toml    # Project dependencies (streamlit, transformers, accelerate, torch, ...)
├── uv.lock           # Locked dependencies
└── README.md         # This file
```

## Screenshots

> _Add a screenshot of the chat UI here (e.g. `docs/chat.png`)._

## License

No LICENSE file is present in this repository — all rights reserved by default. Add one (e.g. MIT) if you want to permit reuse.
