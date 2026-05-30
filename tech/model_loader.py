from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()


def llm():
    api_key  = os.getenv("OLLAMA_API_KEY")
    llm = ChatOpenAI(
        model="gpt-oss:120b",
        base_url="https://ollama.com/v1",
        api_key=api_key,
        temperature=0.2
        
    )
    return llm
# load_dotenv()  # 👈 important
# api_key  = os.getenv("OLLAMA_API_KEY")
# print(api_key)