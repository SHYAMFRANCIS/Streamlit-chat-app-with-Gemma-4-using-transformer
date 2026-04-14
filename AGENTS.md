# AGENTS.md

## Project Overview

- **Type:** Streamlit chat app with Hugging Face Transformers
- **Entry point:** `app.py`
- **Key dependency:** `HF_TOKEN` env var must be set

## Commands

```bash
# Run the app
streamlit run app.py

# Set Hugging Face token (required)
export HF_TOKEN="your_token"
```

## Key Facts

- Model: `google/gemma-4-E4B` (loaded via `AutoModelForImageTextToText`)
- Runs on CPU by default
- Model is cached via `@st.cache_resource` decorator
- Session state manages chat history in `st.session_state.messages`

## Gotchas

- App crashes immediately if `HF_TOKEN` is not set - no fallback
- First model load is slow (minutes on CPU)
- `MODEL_NAME` is hardcoded in `app.py:14` - must be changed to use a different model