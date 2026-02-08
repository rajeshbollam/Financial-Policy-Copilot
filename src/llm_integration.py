from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
load_dotenv()

def get_llm():
    return ChatOpenAI(
        model = "gpt-5-nano-2025-08-07",
        temperature=0,
        max_tokens = 1000,
        openai_api_key = os.getenv("OPENAI_API_KEY")
    )