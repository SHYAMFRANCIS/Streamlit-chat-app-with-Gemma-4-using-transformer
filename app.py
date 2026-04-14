import os
import streamlit as st
from transformers import AutoProcessor, AutoModelForImageTextToText

st.set_page_config(page_title="Gemma Chatbot", page_icon="💬")
st.title("💬 Gemma Chatbot")

HF_TOKEN = os.getenv("HF_TOKEN")
if not HF_TOKEN:
    st.error("HF_TOKEN environment variable not set. Run: export HF_TOKEN='your_token'")
    st.info("Get your token at https://huggingface.co/settings/tokens")
    st.stop()

MODEL_NAME = "google/gemma-4-E4B"


@st.cache_resource
def load_model():
    with st.spinner(f"Loading {MODEL_NAME} (CPU, this may take a few minutes)..."):
        processor = AutoProcessor.from_pretrained(MODEL_NAME, token=HF_TOKEN)
        model = AutoModelForImageTextToText.from_pretrained(MODEL_NAME, token=HF_TOKEN)
    return processor, model


processor, model = load_model()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! I'm Gemma. How can I help you?"}
    ]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            inputs = processor(text=prompt, images=None, return_tensors="pt")
            outputs = model.generate(**inputs, max_new_tokens=512)
            response = processor.batch_decode(outputs, skip_special_tokens=True)[0]
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Settings")
    st.write(f"**Model:** {MODEL_NAME}")
    st.write("**Device:** CPU")
    if st.button("Clear Chat"):
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I'm Gemma. How can I help you?"}
        ]
        st.rerun()
