# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# load_dotenv()
# from langchain_core.prompts import PromptTemplate
# from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_community.vectorstores import Chroma
# from langchain_community.document_loaders import TextLoader

# ### text loader langchain

# #step1:import text loader from langchain_documentloader
# from langchain_community.document_loaders import TextLoader
# #step2:textloader-->file name
# loader=TextLoader('college.txt')
# #step3:upload file
# result=loader.load()
# #step4:show the file content
# print(type(result))
# print(len(result))
# print(result[0])

# ### csv loader langchain
# from langchain_community.document_loaders import CSVLoader
# loader=CSVLoader('SampleSuperStore.csv')
# result=loader.load()
# print(type(result))
# print(len(result))
# print(result[0])

# ### pdf loader langchain
# from langchain_community.document_loaders import PyPDFLoader
# import streamlit as st
# loader=PyPDFLoader('College.pdf')
# result=loader.load()
# st.write(type(result))
# st.write(len(result))
# st.write(result[0])

### directory loader langchain
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
loader = DirectoryLoader(
    path=".",
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

result=loader.load()
print(type(result))
print(len(result))
print(result[0])