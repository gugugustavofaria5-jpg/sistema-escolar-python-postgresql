from conexão import obter_conexao
import psycopg

conexao = obter_conexao()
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
        cursor.execute("SELECT aluno_id FROM alunos WHERE nome = %s", (nome,))
        row = cursor.fetchone()

        if row:
            aluno_id = row[0]
            print("Digite as notas (deixe em branco se não tíver): ")
            n1 = input(" Nota 1 (0-10): ") or None
            n2 = input(" Nota 2 (0-10): ") or None
            n3 = input(" Nota 3 (0-10): ") or None

            try:
                n1 = float(n1) if n1 else None
                n2 = float(n2) if n2 else None
                n3 = float(n3) if n3 else None

                cursor.execute(
                    "INSERT INTO notas (aluno_id, nota1, nota2, nota3) VALUES (%s, %s, %s, %s)",
                    (aluno_id, n1, n2, n3)                
                )
                conexao.commit()
                print("Notas salvas.")
            except ValueError:
                print("Nota inválida.")
        else:
            print("Aluno não encontrado.")
            
    # --- Lista alunos ---
    elif opcao == "3":
        cursor.execute("SELECT aluno_id, nome FROM alunos ORDER BY nome")
        rows = cursor.fetchall()
        if rows:
            for row in rows:
                print(f" {row[0]} - {row[1]}")
        else:
            print("Nenhum aluno cadastrado.")

    # --- Cosultar boletim ---
    elif opcao == "4":
        nome = input("Nome do aluno: ")
        cursor.execute("SELECT aluno_id, nome FROM alunos WHERE nome = %s", (nome,))
        row = cursor.fetchone()

        if row:
            aluno_id = row[0]
            cursor.execute(
                "SELECT nota1, nota2, nota3 FROM notas WHERE aluno_id = %s",
                (aluno_id,)
            )
            nota_row = cursor.fetchone()

            print(f"\nBoletim de {row[1]}:")
            if nota_row:
                notas = [n for n in nota_row if n is not None]
                for i, n in enumerate(nota_row, 1):
                    print(f" Nota {i}: {n if n is not None else '-'}")
                if notas:
                    print(f" Média: {sum(notas) / len(notas):.2f}")
            else:
                print(" Nenhuma nota registrada.")
        else:
            print("Aluno não encontrado.")
    
    # --- Atualizar notas ---
    elif opcao == "5":
        nome = input("Nome do aluno: ")
        cursor.execute("SELECT aluno_id FROM alunos WHERE nome = %s", (nome,))
        row = cursor.fetchone()

        if row:
            aluno_id = row[0]
            print("Digite as novas notas (deixe em branco para manter):")
            n1 = input("  Nota 1: ") or None
            n2 = input("  Nota 2: ") or None
            n3 = input("  Nota 3: ") or None

            try:
                n1 = float(n1) if n1 else None
                n2 = float(n2) if n2 else None
                n3 = float(n3) if n3 else None

                cursor.execute(
                    "UPDATE notas SET nota1 = %s, nota2 = %s, nota3 = %s WHERE aluno_id = %s",
                    (n1, n2, n3, aluno_id)
                )
                conexao.commit()

                if cursor.rowcount == 0:
                    print("Nunhuma nota para atualizar (cadastre antes com a opção 2).")
                else:
                    print("Notas atualizadas.")

            except ValueError:
                print("Nota inválida.")
        else:
            print("Aluno não encontrado.")   

    # --- Excluir aluno ---
    elif opcao == "6":
        nome = input("Nome do aluno: ")
        cursor.execute("DELETE FROM notas WHERE aluno_id = (SELECT aluno_id FROM alunos WHERE nome = %s)", (nome,))
        cursor.execute("DELETE FROM alunos WHERE nome = %s", (nome,))
        conexao.commit()
        print(f"'{nome}' excluído.")

        # --- Sair ---
    elif opcao == "0":
        cursor.close()
        conexao.close()
        print("Saindo...")
        break

    else:
        print("Opção inválida.")