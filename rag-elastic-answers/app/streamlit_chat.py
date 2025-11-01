import streamlit as st
import requests

st.set_page_config(page_title="RAG Elastic Answers", layout="centered")
st.title("RAG Elastic Answers")

q = st.text_input("Ask something:")
if st.button("Search"):
    r = requests.post("http://api:8000/ask", json={"query": q})
    st.json(r.json())
