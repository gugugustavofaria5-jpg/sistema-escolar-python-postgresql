from conexão import opter_conexao
import psycopg

conexao = opter_conexao()
cursor = conexao.cursor()

while True:
    print("=========================")
    print(f"=== SISTEMA ESCOLAR ===")
    print("=========================")

    print("1 - Cadastrar aluno")
    print("2 - Cadastrar notas")
    print("3 - Listar alunos")
    print("4 - Consultar boletim")
    print("5 - Atualizar notas")
    print("6 - Excluir aluno")
    print("0 - Sair")
    opcao = input("Escolha uma opção: ")

    # --- Cadastro de alunos ---

    if opcao == "1":
        nome = input("Nome do aluno: ")
        cursor.execute("INSERT INTO alunos (nome) VALUES (%s)", (nome,))
        conexao.commit()
        print(f"'{nome}' cadastrado.")

    # --- Cadastrar notas ---

    elif opcao == "2":
        nome = input("Nome do aluno: ")
        cursor.execute("SELECT id FROM alunos WHERE nome = %s", (nome,))
        row = cursor.fetchone()

        if row:
            aluno_id = row[0]
            materia = input("Matéria: ")
            try:
                nota = float(input("Nota (0-10): "))
                cursor.execute(
                    "INSERT INTO notas (aluno_id, materia, nota) VALUES (%s, %s, %s)",
                    (aluno_id, materia, nota)
                )
                conexao.commit()
                print(f"Nota de {materia} salva.")
            except ValueError:
                print("Nota inválida.")
        else:
            print("Aluno não encontrado.")

    # --- Lista alunos ---
    elif opcao == "3":
        cursor.execute("SeLECT id, nome FROM alunos ORDEM BY nome")
        rows = cursor.fetchall()
        if rows:
            for row in rows:
                print(f" {row[0]} - {row[1]}")
        else:
            print("Nunhum aluno cadastrado.")

    # --- Cosultar boletim ---
    elif opcao == "4":
        nome = input("Nome do aluno: ")
        cursor.execute("SELECT id, nome FROM alunos WHERE nome = %s", (nome,))

        if row:
            alunos_id = row[0]
            cursor.execute(
                "SELECT materia, nota FROM notas WHERE alunos_id = %s",
                (aluno_id,)
            )
            notas = cursor.fetchall()
            print(f"\nBoletim de {row[1]}:")
            if notas:
                total = 0
                for materia, nota in notas:
                    print(f" {materia}: {nota}")
                    total += nota
                print(f" Média: {total/ len(notas):.2f}")
            else:
                print(" Nenhuma nota registrada.")
        else:
            print("Aluno não encontrado.")
    
    # --- Atualizar notas ---
    elif opcao == "5":
        nome = input("Nome do aluno: ")
        cursor.execute("SELECT id FROM alunos WHERE nome - %s", (nome,))
        row = cursor.fetchone()

        if row:
            aluno_id = row[0]
            materia = input("Matéria a atualizar: ")

            cursor.execute(
                "SELECT nota FROM notas WHELE aluno_id = %s AND materia = %s",
                (aluno_id, materia)
            )
            atual = cursor.fetchone()

            if atual:
                try:
                    nova_nota = float(input(f"Nota nota (atual: {atual[0]}): "))
                    cursor.execute(
                        "UPDATE notas SET nota = %s WHERE aluno_id = %s AND matéria = %s",
                        (nova_nota, aluno_id, materia)
                    )
                    conexao.commit()
                    print(f"Nota de {materia} atualizada.")
                except ValueError:
                    print("Nota inválida.")
            else:
                print("Matéria não encontrada para este aluno.")
        else:
            print("Aluno não encontrado.")

    # --- Excluir aluno ---
    elif opcao == "6":
        nome = input("Nome do aluno: ")
        cursor.execute("DELETE FROM notas WHERE aluno_id = (SELECT id FROM alunos WHERE nome = %s)", (nome,))
        cursor.execute("DELETE FROM alunos WHERE nome = %s", (nome,))
        conexao.commit()
        print(f"'{nome}' excluído.")

        # --- Sair ---
    elif opcao == "0":
        cursor.close()
        conexao.close()
        print("Saíndo...")
        break

    else:
        print("Opção inválida.")