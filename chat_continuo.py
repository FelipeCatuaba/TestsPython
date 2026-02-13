from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash")

prompt = input("Digite sua pergunta: ")

while prompt != "fim":
    resposta = chat.send_message(prompt)
    print("Assistente:", resposta.text)
    print("\n")
    prompt = input("Digite sua pergunta: ")
