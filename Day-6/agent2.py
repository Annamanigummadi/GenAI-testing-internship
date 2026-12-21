from langchain_groq import ChatGroq
import streamlit as st
from dotenv import load_dotenv
load_dotenv()

llm=ChatGroq(model="openai/gpt-oss-20b")

st.title("AI Q&AChatbot")
st.write("My QnA Bot with langchain and groq")
query=st.chat_input("Enter your query: ")

if query:
    st.chat_message("user").write(query)
    result = llm.invoke(query)
    st.chat_message("assistant").write(result.content)
