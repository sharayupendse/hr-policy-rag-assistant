import streamlit as st

from src.rag_pipeline import get_response


st.set_page_config(
    page_title="HR Policy RAG Assistant",
    page_icon="🤖"
)

st.title("🤖 HR Policy Assistant")

user_question = st.text_input(
    "Ask your HR policy question:"
)

if user_question:

    response = get_response(user_question)

    st.write("### Answer:")
    st.write(response)