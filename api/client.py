import requests
import streamlit as st
import os


def get_ollama(input_text):
    response = requests.post(
        "http://localhost:8000/poem/invoke",
        json={"input": {"topic": input_text}}
    )

    print("Status Code:", response.status_code)
    print("Response Text:", response.text)

    return response.json()["output"]["content"]
st.title("langchain demo with llama2 api")
input_text=st.text_input("Write Poem on")
if input_text:
    st.write(get_ollama(input_text))