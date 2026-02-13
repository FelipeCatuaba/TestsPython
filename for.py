dic_cursos = [
    {"nome": "Ana", "curso": "Matemática"},
    {"nome": "Bruno", "curso": "Física"}
]

for elemento in dic_cursos:
    print(elemento["nome"], "estuda", elemento["curso"])

dic_pessoa = {"nome": "Carlos", "idade": 22, "cidade": "São Paulo"}    

for chave, valor in dic_pessoa.items():
    print(chave + ":", valor)