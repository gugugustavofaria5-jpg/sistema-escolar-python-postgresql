alunos = []

while True:
    print(f"=== Menu de opções ===")

    print("[1] opção 1")
    print("[2] opção 2")
    print("[0] opção sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Entrada invalida! Digite apenas números.")
        continue # volta ao inicio do loop sem executar o if/elif
    