import sqlite3

def inicializar_banco():
    # Conecta e cria o arquivo do banco de dados
    conexao = sqlite3.connect('inventory.db')
    cursor = conexao.cursor()

    # Lê o arquivo SQL que você acabou de preencher
    with open('schema.sql', 'r') as f:
        sql_script = f.read()

    # Executa os comandos para criar as tabelas
    cursor.executescript(sql_script)

    conexao.commit()
    conexao.close()
    print("Sucesso! O arquivo 'inventory.db' foi criado.")

if __name__ == "__main__":
    inicializar_banco()