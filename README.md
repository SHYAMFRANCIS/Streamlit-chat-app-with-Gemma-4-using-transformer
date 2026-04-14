# Gemma Chatbot

A Streamlit-powered chat interface for Google's Gemma-4 vision-language model.

## Features

- Real-time chat interface built with Streamlit
- Integrates Google's Gemma-4 model via Hugging Face Transformers
- Session history management
- CPU-based inference

## Prerequisites

- Python 3.10+
- Hugging Face account and access token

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

## Running

```bash
streamlit run app.py
```

The app will open at http://localhost:8501

## Usage

1. Enter your message in the chat input
2. Wait for model response (first load may take a few minutes on CPU)
3. Use "Clear Chat" in sidebar to reset conversation

## Project Structure

```
gemma4/
├── app.py            # Main Streamlit application
├── pyproject.toml   # Project dependencies
├── uv.lock         # Locked dependencies
└── README.md       # This file
```

## License

MIT