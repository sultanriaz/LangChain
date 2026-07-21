
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as stm
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv
load_dotenv()
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
prompt = ChatPromptTemplate.from_messages(
    [
        ("system" , " You are very intelligent super system that can answer questions so answer to each query") , 
        ("user" , "Question:{question}")
        
        
    ]
)
stm.title("LLAMA chatbot")
input_text=stm.text_input("search the topic you want")
llm=Ollama(model="mistral")
output_parser=StrOutputParser()
chain = prompt|llm|output_parser
if stm.button("Submit"):
    if input_text:
        response=chain.invoke({'question' : input_text})
        stm.write(response)
    else :
        stm.warning("Please enter a question")
        