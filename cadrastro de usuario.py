import os

ARQUIVO = "usuarios.txt"

# Criar arquivo caso não exista
if not os.path.exists(ARQUIVO):
    open(ARQUIVO, "w").close()

def cadastrar():
    nome = input("Nome: ")
    idade = input("Idade: ")

    with open(ARQUIVO, "a") as f:
        f.write(f"{nome},{idade}\n")

    print("✅ Usuário cadastrado!")

def listar():
    print("\n--- USUÁRIOS ---")

    with open(ARQUIVO, "r") as f:
        linhas = f.readlines()

    if not linhas:
        print("Nenhum usuário cadastrado.")
        return

    for linha in linhas:
        nome, idade = linha.strip().split(",")
        print(f"Nome: {nome} | Idade: {idade}")

def buscar():
    nome_busca = input("Digite o nome para buscar: ")
    encontrado = False

    with open(ARQUIVO, "r") as f:
        for linha in f:
            nome, idade = linha.strip().split(",")
            if nome.lower() == nome_busca.lower():
                print(f"Encontrado: {nome} - {idade} anos")
                encontrado = True

    if not encontrado:
        print("Usuário não encontrado.")

def menu():
    while True:
        print("\n--- MENU ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Buscar")
        print("4 - Sair")

        op = input("Escolha: ")

        if op == "1":
            cadastrar()
        elif op == "2":
            listar()
        elif op == "3":
            buscar()
        elif op == "4":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

menu()