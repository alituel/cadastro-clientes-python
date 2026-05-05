import sqlite3

# Conectar ao banco
conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()

# Criar tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

# Funções
def cadastrar():
    nome = input("Nome: ")
    email = input("Email: ")
    
    cursor.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    print("Cliente cadastrado com sucesso!\n")

def listar():
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    
    print("\n--- CLIENTES ---")
    for cliente in clientes:
        print(f"ID: {cliente[0]} | Nome: {cliente[1]} | Email: {cliente[2]}")
    print()

def buscar():
    nome = input("Digite o nome: ")
    
    cursor.execute("SELECT * FROM clientes WHERE nome LIKE ?", ('%' + nome + '%',))
    resultados = cursor.fetchall()
    
    print("\n--- RESULTADOS ---")
    for cliente in resultados:
        print(f"ID: {cliente[0]} | Nome: {cliente[1]} | Email: {cliente[2]}")
    print()

# Menu
while True:
    print("1 - Cadastrar cliente")
    print("2 - Listar clientes")
    print("3 - Buscar cliente")
    print("0 - Sair")
    
    opcao = input("Escolha: ")
    
    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "0":
        break
    else:
        print("Opção inválida!\n")

conn.close()