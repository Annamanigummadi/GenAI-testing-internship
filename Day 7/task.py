from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()
model = ChatGroq(model="openai/gpt-oss-20b")
template = ChatPromptTemplate([
    ('system', 'You are a programming expert. Answer the query using {language}'),
    ('user', '{query}')
])

choice = st.selectbox(
    "Select Programming Language",
    ['Python', 'Java', 'C']
)
input = st.text_input("Enter your query:")
if st.button('Submit'):
    if input:
        prompt = template.invoke({
            'language': choice,
            'query': input
        })
        res = model.invoke(prompt)
        st.write(res.content)
