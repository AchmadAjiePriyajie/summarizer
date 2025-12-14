import streamlit as st
import requests

API_URL = "https://router.huggingface.co/hf-inference/models/suriya7/bart-finetuned-text-summarization"
HEADERS = {
    "Authorization": f"Bearer {st.secrets['HF_TOKEN']}",
    "Content-Type": "application/json"
}

st.set_page_config(page_title="Fast Summarizer", page_icon="⚡")
st.title("⚡ Fast Text Summarization (API Based)")

text = st.text_area("Masukkan teks", height=250)

max_len = st.slider("Max length", 50, 300, 150)
min_len = st.slider("Min length", 20, 150, 50)

if st.button("Ringkas"):
    if text.strip() == "":
        st.warning("Teks kosong")
    else:
        with st.spinner("Memproses..."):
            response = requests.post(
                API_URL,
                headers=HEADERS,
                json={
                    "inputs": text,
                    "parameters": {
                        "max_length": max_len,
                        "min_length": min_len,
                        "do_sample": False
                    }
                }
            )

        if response.status_code == 200:
            result = response.json()
            st.success(result[0]["summary_text"])
        else:
            st.error(f"Error: {response.text}")
