from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage 

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

model = ChatGroq(model="openai/gpt-oss-120b", api_key=groq_api_key)


parser = StrOutputParser()
chain = model | parser

# st.title("Groq Integration")
# question = st.chat_input("Enter your query here:")

# def ask(question):
#     return [
#         SystemMessage(content="You are a helpfull assistant your job is to help the user with his query"),
#         HumanMessage(content=question)
#     ]

# if question:
#     st.write(chain.invoke(ask(question)))


# LCEL (LangChain Expression Language)
st.title("Integration LCEL")
language = st.text_input("Enter your prefered language:")
question = st.chat_input("Enter your query here:")

prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpful agent your work is to help user in their own language {language}"),
    ("user","question:{question}")
])

# LCEL
chain = prompt|model|parser
if question:
    language = language or "english"
    st.write(chain.invoke({"language": language,"question":question}))
