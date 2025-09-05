
import streamlit as st

st.title("🧬 QuantumCore Medical LLM Pipeline")
st.write("Upload medical documents and extract insights with LLMs.")

uploaded_file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
if uploaded_file:
    st.success(f"File {uploaded_file.name} uploaded successfully!")
    st.info("⚙️ Processing...")
