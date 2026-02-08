from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os
load_dotenv()

def get_embeddings():
    return OpenAIEmbeddings(
        model = "text-embedding-3-large",
        openai_api_key = os.getenv("OPENAI_API_KEY")
    )