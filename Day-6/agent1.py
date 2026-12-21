from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

model=ChatGroq(model="openai/gpt-oss-20b")


# # prompt1 = [
# #     ("system", "You are a Java programming expert. Always answer Java-related questions with Java code."),
# #     ("human", "Write a Java program to sort an array in ascending order.")
# # ]

# # result = model.invoke(prompt1)
# # print(result.content)

# # prompt2 = [
# #     {'role': 'system', 'content': 'Behave like a Java developer'},
# #     {'role': 'user', 'content': 'Write a program to sort an array in ascending order'}
# # ]
history=[]
while True:
    query = input("you::")
    prompt=[{'role':'user','content':query}]
    history.append(prompt)
    result = model.invoke(prompt)
    print(result.content)
    history.append(result)
    print('AI:: ',result.content)

# ##Using list
# # history=[]
# # while True:
# #     query = input("Enter your prompt")
# #     history.append(query)
# #     result = model.invoke(history)
# #     history.append(result.content)
# #     print(result.content)

# ##Prompt 3-ChatPromptTemplate

# from langchain_core.prompts import ChatPromptTemplate

# # template = ChatPromptTemplate([
# #     ("system", "You are a programmer"),
# #     ("human", "Write a program to sort an array in {language}")
# # ])

# # query=input('Enter your prompt:')
# # template2 = ChatPromptTemplate([
# #     ("system", 'you are a translator and please translate in {language}'),
# #     ("human", '{query}')
# # ])

# # prompt = template2.invoke({"language": "telugu",'query':'how are you?'})

# # result = model.invoke(prompt)

# # print(result.content)

# #using streamlit
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import streamlit as st

from dotenv import load_dotenv
load_dotenv()
model=ChatGroq(model="openai/gpt-oss-20b")


# template=ChatPromptTemplate([('system','you are a translator and please translate the text to {language}'),
#                            ('user','{query}')])

# input=st.text_input("Enter your query: ")
# prompt=template.invoke({'language':'telugu', 'query':input})
# res=model.invoke(prompt)
# if st.button('Submit'):
#     st.write(res.content)


#using streamlit dropdown()
# template=ChatPromptTemplate([('system','you are a translator and please translate the text to {language}'),
#                            ('user','{query}')])
#using one dropdown
# choice = st.selectbox(
#     "select choice",
#     ['telugu','hindi','tamil','malayalam']
# )

# input=st.text_input("Enter your query: ")
# prompt=template.invoke({'language':choice, 'query':input})
# res=model.invoke(prompt)
# if st.button('Submit'):
#     st.write(res.content)

##using two dropdown
# animal = st.selectbox(
#     "Select the animal",
#     ['Dog','Cat','Elephant','Tiger']
# )

# lines = st.selectbox(
#     "Select number of lines",
#     ['20','50','100','200']
# )

# # prompt = f"Write an essay on {animal} in {lines} lines."

# # if st.button("submit"):
# #     result = model.invoke(prompt)
# #     st.write(result.content)

# template = ChatPromptTemplate([
#     ("user", "Write an essay on {animal} in {lines} lines.")
# ])

# if st.button("Submit"):
#     prompt = template.invoke({
#         "animal": animal,
#         "lines": lines
#     })
#     result = model.invoke(prompt)
#     st.write(result.content)

