from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash")

countResponses = 0

while countResponses < 3:
    user_input = input("Você: ")
    resposta = chat.send_message(user_input)
    print("Assistente:", resposta.text)
    countResponses += 1

print(chat.get_history())
