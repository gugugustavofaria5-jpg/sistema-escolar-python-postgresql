import getpass
import psycopg

def obter_conexao():
    senha = getpass.getpass("Digite a senha do PostgreSQL: ")
    return psycopg.connect(
        dbname="sistema_escolar",
        user="postgres",
        password=senha,
        host="localhost",
        port="5432"
    )
