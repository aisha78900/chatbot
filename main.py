import os
from dotenv import load_dotenv
import chainlit as cl
import requests

load_dotenv()
api_key = os.getenv("OPENROUTER_API_KEY")
model_name = "mistralai/Mistral-7B-Instruct-v0.2"

headers = {
    "content-type": "application/json",
    "Authorization": f"Bearer {api_key}",
    "HTTP-Referrer": "http://localhost:8000"
}

@cl.on_chat_start
async def start():
    cl.user

def main():
    print("Hello from chatbot!")


if __name__ == "__main__":
    main()
