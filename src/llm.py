import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv(dotenv_path=".env")

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
)