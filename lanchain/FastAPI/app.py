import os
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from fastapi import FastAPI
from langchain_groq import ChatGroq
from langserve import add_routes

# load env
load_dotenv()
api_key= os.getenv("GROQ_API_KEY")

# model
model = ChatGroq(api_key=api_key,model="openai/gpt-oss-120b")

# parser
parser = StrOutputParser()

# prompt
prompt = ChatPromptTemplate.from_messages([
    ("system","You are a helpful agent your work is to help user in their own language {language}"),
    ("user","question:{question}")
])

# chain
chain = prompt|model|parser


# define app
app = FastAPI(
    title="Langserve implemenation",
    description="Using langserve and FastAPI"
)

# route
add_routes( 
    app,
    chain,
    path="/chat",
)

# run main
if __name__==("__main__"):
    import uvicorn
    uvicorn.run(app, host="localhost",port=8000)