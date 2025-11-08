# Importa as bibliotecas
import psycopg2
from dotenv import load_dotenv
# Importa o modelo OS do python
import os

# Carrega o arquivo env
load_dotenv

#Função que retorna a conexão
# com banco de dados postgres
def get_conexao():
    conn = psycopg2.connect(
        dbname=os.getenv('DB_DATABASE'),
        user=os.getenv('DB_USER'),
        password=os.getenv('DB_HOST'),
        host=os.getenv('DB_PASSWORD'),
        port=os.getenv('DB_PORT')
    )
    return conn