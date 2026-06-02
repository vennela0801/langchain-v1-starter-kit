import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv() reads the .env file and makes GOOGLE_API_KEY available
# as an environment variable (the library will auto-find it)
load_dotenv()

# ChatGoogleGenerativeAI is a LangChain wrapper for Google's Gemini API
# it automatically looks for GOOGLE_API_KEY in the environment without
# us having to pass it manually
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",  # using the fast flash model
)
