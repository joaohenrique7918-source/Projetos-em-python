import os

ARQUIVO = "tickets.txt"

# cria arquivo se não existir
if not os.path.exists(ARQUIVO):
    open(ARQUIVO, "w").close()

def criar_ticket():
    titulo = input("Título do problema: ")
    descricao = input("Descrição: ")

    with open(ARQUIVO, "a") as f:
        f.write(f"{titulo}|{descricao}|Aberto\n")

    print("✅ Ticket criado!")

def listar_tickets():
    print("\n--- TICKETS ---")

    with open(ARQUIVO, "r") as f:
        linhas = f.readlines()

    if not linhas:
        print("Nenhum ticket encontrado.")
        return

    for i, linha in enumerate(linhas):
        titulo, desc, status = linha.strip().split("|")
        print(f"{i+1} - {titulo} | {status}")

def resolver_ticket():
    listar_tickets()
    num = int(input("Digite o número do ticket: "))

    with open(ARQUIVO, "r") as f:
        linhas = f.readlines()

    if 0 < num <= len(linhas):
        titulo, desc, status = linhas[num-1].strip().split("|")
        linhas[num-1] = f"{titulo}|{desc}|Resolvido\n"

        with open(ARQUIVO, "w") as f:
            f.writelines(linhas)

        print("✅ Ticket resolvido!")
    else:
        print("Número inválido.")

def menu():
    while True:
        print("\n--- MENU ---")
        print("1 - Criar ticket")
        print("2 - Listar tickets")
        print("3 - Resolver ticket")
        print("4 - Sair")

        op = input("Escolha: ")

        if op == "1":
            criar_ticket()
        elif op == "2":
            listar_tickets()
        elif op == "3":
            resolver_ticket()
        elif op == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

menu()