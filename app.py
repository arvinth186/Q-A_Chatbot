import streamlit as st
import openai
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
import time

import os
from dotenv import load_dotenv

load_dotenv()

## Langsmiht API Key
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT_NAME"] = "Q&A Chatbot"

## Prompt Template
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the user queries"),
        ("user","Question: {question}"),
    ]
)

# def generate_response(question,api_key,llm,temperature,max_tokens):
#     openai.api_key = api_key
#     llm=ChatOpenAI(model=llm)
#     output_parser = StrOutputParser()
#     chain = prompt | llm | output_parser
#     response = chain.invoke({"question": question})
#     return response

def generate_response(question,api_key,llm,temperature,max_tokens,provider):
    if provider == "OpenAI":
        openai.api_key = api_key
        llm=ChatOpenAI(model=llm,temperature=temperature,max_tokens=max_tokens)
    elif provider == "Groq":
        llm=ChatGroq(model=llm,temperature=temperature,max_tokens=max_tokens)
    
    output_parser = StrOutputParser()
    chain = prompt | llm | output_parser # LSM Chain
    response = chain.invoke({"question": question})
    return response

# Typing effect function
def type_text(text, delay=0.02):
    """Simulate typing effect when displaying chatbot response."""
    display_box = st.empty()
    displayed_text = ""
    for char in text:
        displayed_text += char
        display_box.markdown(f"**Chatbot:** {displayed_text}▌")  # Add blinking cursor effect
        time.sleep(delay)
    display_box.markdown(f"**Chatbot:** {displayed_text}")  # Final text without cursor


## Streamlit App

st.title("Q&A Chatbot")

st.sidebar.title("Settings")
provider = st.sidebar.selectbox("Model Provider", ["OpenAI", "Groq"])
if provider == "OpenAI":
    llm = st.sidebar.selectbox("Select LLM Model", ["gpt-4-turbo", "gpt-4o", "gpt-4"])
elif provider == "Groq":
    llm = st.sidebar.selectbox("Select Groq Model", ["llama-3.3-70b-versatile", "mixtral-8x7b", "gemma-7b-it"])

api_key = st.sidebar.text_input("API Key", type="password")

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7)
max_tokens = st.sidebar.slider("Max Tokens", 50, 300, 150)


# MAke interface for user to enter question
st.write("Enter your question below:")
user_input = st.text_area("You:", height=100)

if user_input:
    if not api_key:
        st.error("⚠️ Please enter your API key in the sidebar.")
    else:
        with st.spinner("🤔 Thinking..."):
            response = generate_response(user_input, api_key, llm, temperature, max_tokens, provider)

        # Display response with typing effect
        type_text(response)
else:
    st.info("💡 Enter a question above to get a response.")