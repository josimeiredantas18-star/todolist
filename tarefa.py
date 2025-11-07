# Importa a conexao criada
from conexao import get_conexao

# Importa a biblioteca psycog2
from psycopg2.extras import RealDictCursor

# Importa o jason flask para retorna os dados 
from flask import jsonify

def buscar_tarefas():
    conn = get_conexao()
    Cursor = conn.cursor(cursor_factory=RealDictCursor)
    Cursor.execute(
        "SELECT id, nome, descricao FROM tarefas;"
    )
    # Busca todos os registros na tabela 
    tarefas = Cursor.fetchall()

    # Fecha as conexões 
    Cursor.close()
    conn.close()

    return jsonify(tarefas)