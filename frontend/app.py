# frontend/app.py
import streamlit as st
import requests

st.set_page_config(page_title="LLaMA Text Summarizer", page_icon="📝")
st.title("📝 LLaMA Text Summarizer")

st.write("Paste text below and click **Summarize**. Runs LLaMA locally via Ollama.")

user_input = st.text_area(
    "Enter your text here:",
    height=250,
    placeholder="Paste an article, notes, or any long text..."
)

with st.expander("Optional settings"):
    api_url = st.text_input("Backend URL", value="http://localhost:8000/summarize/")
    max_chars = st.slider("Max characters to send (prevent huge requests)", 200, 8000, 4000)

if st.button("Summarize"):
    if not user_input.strip():
        st.error("Please paste some text first.")
    else:
        try:
            chunk = user_input[:max_chars]
            with st.spinner("Summarizing..."):
                resp = requests.post(api_url, data={"text": chunk}, timeout=180)
            if resp.status_code == 200:
                summary = resp.json().get("summary", "")
                st.subheader("Summary")
                st.write(summary)
            else:
                st.error(f"Error {resp.status_code}: {resp.text}")
        except requests.RequestException as e:
            st.error(f"Could not reach backend: {e}")
