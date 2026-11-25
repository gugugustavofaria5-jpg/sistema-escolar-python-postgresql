from conexão import obter_conexao
import psycopg
import re

conexao = obter_conexao()
cursor = conexao.cursor()

def listar_alunos():
    cursor.execute("SELECT aluno_id, nome FROM alunos ORDER BY nome")
    rows = cursor.fetchall()
    if rows:
        print("\n  ID - Nome")
        for row in rows:
            print(f"  {row[0]} - {row[1]}")
    else:
        print("Nenhum aluno cadastrado.")
    return rows

def pedir_id():
    try:
        return int(input("Digite o ID: "))
    except ValueError:
        return None

def pedir_notas():
    n1 = input("  Nota 1 (0-10): ").strip() or None
    n2 = input("  Nota 2 (0-10): ").strip() or None
    n3 = input("  Nota 3 (0-10): ").strip() or None

    n1 = float(n1) if n1 else None
    n2 = float(n2) if n2 else None
    n3 = float(n3) if n3 else None

    for n in filter(None, [n1, n2, n3]):
        if n < 0 or n > 10:
            raise ValueError

    return n1, n2, n3

def limpar_nome():
    nome = input("Nome do aluno: ").strip().upper()
    nome = re.sub(r'\s+', ' ', nome)
    nome = re.sub(r'[^A-ZÀ-Ú0-9 ]', '', nome)
    return nome.strip()

try:
    while True:
        print("=========================")
        print("=== SISTEMA ESCOLAR ===")
        print("=========================")
        print("1 - Cadastrar aluno")
        print("2 - Cadastrar notas")
        print("3 - Listar alunos")
        print("4 - Consultar boletim")
        print("5 - Atualizar notas")
        print("6 - Excluir aluno")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")

        # --- 1 - Cadastrar aluno ---
        if opcao == "1":
            nome = limpar_nome()
            if not nome:
                print("Nome não pode ser vazio.")
            else:
                cursor.execute(
                    "SELECT aluno_id FROM alunos WHERE LOWER(nome) = LOWER(%s)",
                    (nome,)
                )
                if cursor.fetchone():
                    print(f"'{nome}' já está cadastrado.")
                else:
                    cursor.execute("INSERT INTO alunos (nome) VALUES (%s)", (nome,))
                    conexao.commit()
                    print(f"'{nome}' cadastrado.")

        # --- 2 - Cadastrar notas ---
        elif opcao == "2":
            listar_alunos()
            aluno_id = pedir_id()
            if aluno_id is None:
                print("ID inválido.")
            else:
                cursor.execute("SELECT nome FROM alunos WHERE aluno_id = %s", (aluno_id,))
                row = cursor.fetchone()
                if not row:
                    print("Aluno não encontrado.")
                else:
                    cursor.execute("SELECT nota_id FROM notas WHERE aluno_id = %s", (aluno_id,))
                    if cursor.fetchone():
                        print("Notas já existem. Use a opção 5 para atualizar.")
                    else:
                        print(f"Digitando notas de {row[0]}:")
                        try:
                            n1, n2, n3 = pedir_notas()
                            cursor.execute(
                                "INSERT INTO notas (aluno_id, nota1, nota2, nota3) VALUES (%s, %s, %s, %s)",
                                (aluno_id, n1, n2, n3)
                            )
                            conexao.commit()
                            print("Notas salvas.")
                        except ValueError:
                            print("Nota inválida. Use valores entre 0 e 10.")

        # --- 3 - Listar alunos ---
        elif opcao == "3":
            listar_alunos()

        # --- 4 - Consultar boletim ---
        elif opcao == "4":
            listar_alunos()
            aluno_id = pedir_id()
            if aluno_id is None:
                print("ID inválido.")
            else:
                cursor.execute("SELECT nome FROM alunos WHERE aluno_id = %s", (aluno_id,))
                row = cursor.fetchone()
                if not row:
                    print("Aluno não encontrado.")
                else:
                    cursor.execute(
                        "SELECT nota1, nota2, nota3 FROM notas WHERE aluno_id = %s",
                        (aluno_id,)
                    )
                    nota_row = cursor.fetchone()
                    print(f"\nBoletim de {row[0]}:")
                    if nota_row:
                        notas = [n for n in nota_row if n is not None]
                        for i, n in enumerate(nota_row, 1):
                            print(f"  Nota {i}: {n if n is not None else '—'}")
                        if notas:
                            print(f"  Média: {sum(notas) / len(notas):.2f}")
                    else:
                        print("  Nenhuma nota registrada.")

        # --- 5 - Atualizar notas ---
        elif opcao == "5":
            listar_alunos()
            aluno_id = pedir_id()
            if aluno_id is None:
                print("ID inválido.")
            else:
                cursor.execute("SELECT nome FROM alunos WHERE aluno_id = %s", (aluno_id,))
                row = cursor.fetchone()
                if not row:
                    print("Aluno não encontrado.")
                else:
                    print(f"Atualizando notas de {row[0]}:")
                    try:
                        n1, n2, n3 = pedir_notas()
                        cursor.execute(
                            "UPDATE notas SET nota1 = %s, nota2 = %s, nota3 = %s WHERE aluno_id = %s",
                            (n1, n2, n3, aluno_id)
                        )
                        conexao.commit()
                        if cursor.rowcount == 0:
                            print("Nenhuma nota para atualizar (cadastre antes com a opção 2).")
                        else:
                            print("Notas atualizadas.")
                    except ValueError:
                        print("Nota inválida. Use valores entre 0 e 10.")

        # --- 6 - Excluir aluno ---
        elif opcao == "6":
            listar_alunos()
            aluno_id = pedir_id()
            if aluno_id is None:
                print("ID inválido.")
            else:
                cursor.execute("SELECT nome FROM alunos WHERE aluno_id = %s", (aluno_id,))
                row = cursor.fetchone()
                if not row:
                    print("Aluno não encontrado.")
                else:
                    cursor.execute("DELETE FROM notas WHERE aluno_id = %s", (aluno_id,))
                    cursor.execute("DELETE FROM alunos WHERE aluno_id = %s", (aluno_id,))
                    conexao.commit()
                    print(f"'{row[0]}' excluído.")

        # --- 0 - Sair ---
        elif opcao == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")

except psycopg.Error as e:
    print(f"Erro no banco de dados: {e}")
except KeyboardInterrupt:
    print("\nSaindo...")
finally:
    cursor.close()
    conexao.close()
