from google import genai
import os
from dotenv import load_dotenv
import pandas as pd

load_dotenv()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

chat = client.chats.create(model="gemini-2.5-flash")


perguntas_sobre_espaco = [
    "Qual é o planeta mais próximo do Sol?",
    "Quantas luas tem Marte?"
]

def create_file(perguntas, nome_arquivo):
    with open(nome_arquivo, "w", encoding="utf-8") as arquivo:
        for pergunta in perguntas:
            arquivo.write(f"{pergunta}\n\n")

def read_files(nome_arquivo):
    linhas = []
    with open(nome_arquivo, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            linhas.append(linha.strip())
        return linhas

def askQuestions(lista_perguntas):
    respostas = []
    for pergunta in lista_perguntas:
        resposta = chat.send_message(pergunta)
        respostas.append(resposta.text)
    return respostas

def create_csv(respostas, nome_arquivo_saida):
    df = pd.DataFrame({'Respostas': respostas})
    df.to_csv(nome_arquivo_saida, index=False, encoding='utf-8')

def answers_csv(arquivo_respostas):
    return pd.read_csv(arquivo_respostas, encoding='utf-8')

def print_respostas_legivel(df):
    """Imprime as respostas de forma legível com quebras de linha"""
    print("\n" + "="*80)
    print("RESPOSTAS".center(80))
    print("="*80 + "\n")
    
    for idx, resposta in enumerate(df['Respostas'], 1):
        if pd.isna(resposta) or resposta == "":
            print(f"{idx}. [SEM RESPOSTA]")
        else:
            print(f"{idx}. {resposta[:100]}..." if len(str(resposta)) > 100 else f"{idx}. {resposta}")
        print("-"*80)
    print()    

def main():
    arquivo_perguntas = "perguntas_espaço.txt"
    arquivo_respostas = "respostas.csv"
    
    create_file(perguntas_sobre_espaco, arquivo_perguntas)
    lista_perguntas = read_files(arquivo_perguntas)
    create_csv(askQuestions(lista_perguntas), arquivo_respostas)
    
    df = answers_csv(arquivo_respostas)
    print_respostas_legivel(df)

main()