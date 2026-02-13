import random

messy_names = [
    "jOhN dOe SiLvA",
    "mArIa  GaRcIa pErEz",
    "cArLoS aNtOnIo OlIvEiRa",
    "aNa   BeAtRiZ sAnToS",
    "pEdRo hEnRiQuE cOsTa"
]

lista_salas = ["Sala A", "Sala B", "Sala C", "Sala D"]

def main():
    for nome in messy_names:
        aluno = aloca_aluno_salas(nome, lista_salas)
        print(f"Aluno: {aluno['nome']} - Sala: {aluno['sala']}")

def clean_name(name):
    # Remove extra spaces and convert to uppercase
    #  Adiciona um espaçador entre as partes do nome
    return " ".join(name.upper().split())

def aloca_aluno_salas(nomes, salas):
    sala_do_aluno = random.choices(salas)[0]

    dict_aluno ={
        "nome": clean_name(nomes),
        "sala": sala_do_aluno
    }

    return dict_aluno


main()