"""
Exemplo de Laboratório (AppSec) - Versão corrigida contra SQL Injection.
Utiliza consulta parametrizada (placeholders) para separar comando SQL de dados.
"""
import sqlite3


def inicializar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'senha_super_segura_lab')")
    conn.commit()
    return conn


def login_seguro(conn, usuario, senha):
    cursor = conn.cursor()
    # MITIGAÇÃO: consulta parametrizada impede que a entrada altere a lógica da query
    query = "SELECT id, username FROM usuarios WHERE username = ? AND password = ?"
    cursor.execute(query, (usuario, senha))
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = inicializar_banco()
    print("=== Laboratório AppSec: Login (Versão Corrigida) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")

    resultado = login_seguro(conexao, user, pwd)
    if resultado:
        print(f"[+] Login realizado como: {resultado[1]}")
    else:
        print("[-] Credenciais inválidas.")
