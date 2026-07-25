from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
import os
import uvicorn
from langserve import add_routes
app = FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple api server"
)
llm=ChatOllama(model="mistral:latest")
prompt1 = ChatPromptTemplate.from_template(
    "Write a poem about {topic}"
)

add_routes(
     app,
        prompt1|llm ,
        path="/poem"
)
if __name__=="__main__":
    uvicorn.run(app, host="localhost", port=8000)