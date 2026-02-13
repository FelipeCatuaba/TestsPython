# Dicionário chave e valor

lista_nomes = ["Ana", "Bruno", "Carlos", "Diana"]
lista_idades = [25, 30, 22, 28]

dic_nomes_idades = {}
for i in range(len(lista_nomes)):
    dic_nomes_idades[lista_nomes[i]] = lista_idades[i]

# Acesso aos valores do dicionário
idade_bruno = dic_nomes_idades["Bruno"]
dic_nomes_idades.get("Carlos")

dic_nomes_idades.pop("Diana")

# todos os itens
itens = dic_nomes_idades.items()

# todas as chaves
chaves = dic_nomes_idades.keys()        

# todos os valores
valores = dic_nomes_idades.values()

# dicionário com lista
dic_cursos = [
    {"nome": "Ana", "curso": "Matemática"},
    {"nome": "Bruno", "curso": "Física"}
]