# # import textcharacter
# # from langchain_text_splitters import CharacterTextSplitter
# # from langchain_community.document_loaders import TextLoader
# # # set the parameter of text chunk
# # loader=TextLoader('college.txt')
# # text=loader.load()
# # splitter=CharacterTextSplitter(
# #     chunk_size=25,
# #     chunk_overlap=10
# # )
# # # supply your text in text chunks
# # chunks=splitter.split_text(text[0].page_content)
# # # show your data
# # print(len(chunks))
# # print(chunks[0])


# ###using streamlit

# # from langchain_text_splitters import CharacterTextSplitter
# # import streamlit as st
# # from langchain_community.document_loaders import TextLoader
# # loader=TextLoader('college.txt')
# # text=loader.load()
# # splitter=CharacterTextSplitter(
# #     chunk_size=25,
# #     chunk_overlap=10
# # )
# # chunks=splitter.split_text(text[0].page_content)
# # st.write(len(chunks))
# # st.write(chunks[0])


# ###Recursive character text splitter

# #import RecursiveCharacterTextSplitter and Doc loader
# # from langchain_text_splitters import RecursiveCharacterTextSplitter
# # from langchain_community.document_loaders import TextLoader
# # loader=TextLoader('college.txt')
# # text=loader.load()
# # splitter=RecursiveCharacterTextSplitter(
# #     chunk_size=25,
# #     chunk_overlap=10
# # )
# # chunks=splitter.split_text(text[0].page_content)
# # print(len(chunks))
# # print(chunks[0])


# #with python language
# from langchain_text_splitters import (RecursiveCharacterTextSplitter,Language)
# text = """
# class Student:
#     def __init__(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade

#     def get_details(self):
#         return self.name

#     def is_passing(self):
#         return self.grade >= 6.0


# # Example usage
# student1 = Student("Aarav", 20, 8.2)
# print(student1.get_details())

# if student1.is_passing():
#     print("The student is passing.")
# else:
#     print("The student is not passing.")
# """
# splitter = RecursiveCharacterTextSplitter.from_language(
#     language=Language.PYTHON,
#     chunk_size=25,
#     chunk_overlap=10
# )
# chunks = splitter.split_text(text)
# print(len(chunks))
# print(chunks[0])

# for i,chunk in enumerate(chunks):
#     print('\nChunk {i+1}')
#     print(chunk)




# with Java language
from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
class Student {
    String name;
    int age;
    double grade;

    Student(String name, int age, double grade) {
        this.name = name;
        this.age = age;
        this.grade = grade;
    }

    String getDetails() {
        return name;
    }

    boolean isPassing() {
        return grade >= 6.0;
    }

    public static void main(String[] args) {
        Student student1 = new Student("Aarav", 20, 8.2);

        System.out.println(student1.getDetails());

        if (student1.isPassing()) {
            System.out.println("The student is passing.");
        } else {
            System.out.println("The student is not passing.");
        }
    }
}
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.JAVA,
    chunk_size=25,
    chunk_overlap=10
)

chunks = splitter.split_text(text)

print(len(chunks))

for i, chunk in enumerate(chunks):
    print(f'\nChunk {i+1}')
    print(chunk)

