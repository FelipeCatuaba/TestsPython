def main():
    nova_lista_emails = []
    with open("resumos_emails.txt", "r", encoding="utf-8") as arquivo:
        resumos = arquivo.readlines()
        for resumo in resumos:
            nova_lista_emails.append(resumo.strip())
        print(nova_lista_emails)

main()