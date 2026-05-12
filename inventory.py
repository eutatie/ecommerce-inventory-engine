import sqlite3

def adicionar_produto(sku, nome, preco, quantidade):
    try:
        conexao = sqlite3.connect('inventory.db')
        cursor = conexao.cursor()
        cursor.execute('''
            INSERT INTO produtos (sku, nome, preco, quantidade)
            VALUES (?, ?, ?, ?)
        ''', (sku, nome, preco, quantidade))
        conexao.commit()
        print(f"Produto '{nome}' adicionado com sucesso!")
    except sqlite3.IntegrityError:
        print(f"Aviso: O SKU '{sku}' já existe.")
    finally:
        conexao.close()

def registrar_venda(sku, quantidade_venda):
    try:
        conexao = sqlite3.connect('inventory.db')
        cursor = conexao.cursor()

        # Tenta diminuir o estoque
        cursor.execute('''
            UPDATE produtos 
            SET quantidade = quantidade - ? 
            WHERE sku = ?
        ''', (quantidade_venda, sku))

        if cursor.rowcount > 0:
            cursor.execute('''
                INSERT INTO vendas (produto_id, quantidade_vendida)
                SELECT id, ? FROM produtos WHERE sku = ?
            ''', (quantidade_venda, sku))
            
            conexao.commit()
            print(f"Venda de {quantidade_venda} unidades do SKU {sku} realizada!")
        else:
            print(f"Erro: SKU {sku} não encontrado.")

    except sqlite3.IntegrityError:
        print(f"Venda CANCELADA: Estoque insuficiente para o SKU {sku}.")
    finally:
        conexao.close()
def gerar_relatorio():
    try:
        conexao = sqlite3.connect('inventory.db')
        cursor = conexao.cursor()
        cursor.execute('SELECT sku, nome, preco, quantidade FROM produtos')
        produtos = cursor.fetchall()

        print("\n=== RELATÓRIO DE ESTOQUE ATUAL ===")
        print(f"{'SKU':<12} | {'Produto':<20} | {'Preço':<8} | {'Qtd'}")
        print("-" * 50)
        for p in produtos:
            print(f"{p[0]:<12} | {p[1]:<20} | R${p[2]:<7.2f} | {p[3]}")
    finally:
        conexao.close()

# TESTES DO SISTEMA
if __name__ == "__main__":
    adicionar_produto('CAFE-001', 'Café Gourmet 500g', 25.90, 50)
    
    print("\n--- Iniciando testes de venda ---")
    registrar_venda('CAFE-001', 10)
    registrar_venda('CAFE-001', 1000)
    
    gerar_relatorio()