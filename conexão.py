import getpass
import psycopg

senha = getpass.getpass("Digite a senha do PostgreSQL: ")

try:
    with psycopg.connect(
        dbname="sistema_escolar",
        user="postgres",
        password=senha,
        host="localhost",
        port="5432"
    )as conexao:

        print("Conexão com PostgreSQL estabelecida com sucesso!")

        with conexao.cursor() as cursor:
            cursor.execute("SELECT current_database(), current_user")

            resultado = cursor.fetchone()

            print("Banco de dados:", resultado[0])
            print("Usuário:", resultado[1])

except psycopg.Error as erro: 
    print(f"Erro ao conectar ao banco de dados: {erro}")

        