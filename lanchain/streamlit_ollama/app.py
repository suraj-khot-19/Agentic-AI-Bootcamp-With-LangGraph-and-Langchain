from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import OllamaLLM
from dotenv import load_dotenv

import streamlit as st 
import os

load_dotenv()

prompt  = ChatPromptTemplate.from_messages(
    [

    ("system","You are a assistant your job is to help user with the correct answer. Donot explain in deep just answer with proper short explaination"),
    ("user","Question: {question}")
    ]
)

llm = OllamaLLM(model='llama3.1')

parser = StrOutputParser()
chain = prompt|llm|parser

st.title("Call llama 3.2 by inserting input below")
input_question = st.text_input("Enter question:")

if input_question:
    st.write(chain.invoke({
        "question": input_question
    }))