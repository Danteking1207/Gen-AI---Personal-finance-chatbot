import streamlit as st
from chatbot.nlp import process_user_query
from chatbot.finance_logic import get_finance_advice
from chatbot.utils import format_response

st.set_page_config(page_title="Personal Finance Chatbot", page_icon="💰")

st.title("💰 Personal Finance Chatbot")
st.write("Ask me about **savings, taxes, or investments**.")

user_type = st.selectbox("Who are you?", ["Student", "Professional"])
query = st.text_input("Type your financial question here:")

if st.button("Get Advice"):
    if query.strip():
        intent = process_user_query(query)
        response = get_finance_advice(query, user_type, intent)
        st.success(format_response(response))
    else:
        st.warning("⚠️ Please enter a question.")
