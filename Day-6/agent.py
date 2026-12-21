# # import langchain
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv

# # use dotenv
# load_dotenv()

# # mention the model name
# model=ChatGroq(model="openai/gpt-oss-20b")
# # supply prompt
# prompt="Explain about india"
# result=model.invoke(prompt)

# # show result
# print(result.content)



# # Using Streamlit
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv
# import streamlit as st

# # use dotenv
# load_dotenv()

# # mention the model name
# model = ChatGroq(model="openai/gpt-oss-20b")

# # supply prompt
# prompt = st.text_input("You:")

# if prompt:
#     result = model.invoke(prompt)
#     st.write(result.content)


# # Using LangChain
# from langchain_groq import ChatGroq
# from dotenv import load_dotenv

# # use dotenv
# load_dotenv()

# # mention the model name
# model = ChatGroq(model="openai/gpt-oss-20b")

# while True:
#     prompt = input("you:: ")
#     result = model.invoke(prompt)
#     print(result.content)


# Use List
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# use dotenv
load_dotenv()

# mention the model name
model = ChatGroq(model="openai/gpt-oss-20b")
li = []

while True:
    prompt = input("you:: ")
    li.append(prompt)
    result = model.invoke(li)
    li.append(result)
    print(result.content)
