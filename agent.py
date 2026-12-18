from langchain_openai import ChatOpenAI
# import streamlit as st
from dotenv import load_dotenv
load_dotenv() 


# # model = ChatOpenAI(model='gpt-4o', temperature=0.5, max_tokens=100) 

# # prompt = st.text_input('Enter your prompt:')
# # if st.button("Submit"):
# #     if prompt:
# #         result = model.invoke(prompt)
# #         st.write(result.content)
# #     else:
# #         st.warning("Please enter prompt")
model = ChatOpenAI(model='gpt-4o')
# prompt=[('system','behave like a javascript developer'),
#         ('user','write a program to find the sum of first 10 natural numbers')]
# result = model.invoke(prompt)
# print(result.content)

# prompt = [{"role": "system","content": "Behave like a JavaScript developer"},
#     {"role": "user","content": "Write a program to sort an array"}]
# result = model.invoke(prompt)
# print(result.content)

# prompt=input("Enter prompt:")
# prompt=[{'role':'user','content':prompt}]
# result = model.invoke(prompt)
# print(result.content)

s_in=input("Enter system prompt")
u_in=input("Enter user prompt")

prompt=[
    {'role':'system','content':s_in},
    {'role':'user','content':u_in}
]
result = model.invoke(prompt)
print(result.content)

