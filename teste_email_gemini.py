from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash")

lista_emails = [
    "Assunto: Reunião de projeto\nCorpo: Discussão sobre cronograma e entregas do próximo sprint",
    "Assunto: Atualização de sistema\nCorpo: Novo patch de segurança disponível para instalação",
    "Assunto: Relatório mensal\nCorpo: Análise de desempenho e métricas do mês anterior",
]

def Resume_email(lista_emails):
    lista_resumos = []
    for numero, email in enumerate(lista_emails):
        prompt = f"Resuma o seguinte email:\n{email}\nResumo:"
        resposta = chat.send_message(prompt)
        lista_resumos.append(resposta.text)
        print(f"Email {numero + 1}: {resposta.text}\n")
    return lista_resumos

def main():
    with open("resumos_emails.txt", "w", encoding="utf-8") as arquivo:
        resumos = Resume_email(lista_emails)
        for resumo in resumos:
            arquivo.write(resumo + "\n")
    return resumos

main()        
    