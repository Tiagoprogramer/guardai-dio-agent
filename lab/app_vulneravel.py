"""
Exemplo de Laboratório (AppSec) - Código propositalmente vulnerável a SQL Injection.
Uso exclusivo para testes educacionais em ambiente local controlado.
"""
import sqlite3


def inicializar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'senha_super_segura_lab')")
    conn.commit()
    return conn


def login_inseguro(conn, usuario, senha):
    cursor = conn.cursor()
    # VULNERABILIDADE: concatenação direta da entrada do usuário na query SQL
    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    conexao = inicializar_banco()
    print("=== Laboratório AppSec: Login (Versão Vulnerável) ===")
    user = input("Usuário: ")
    pwd = input("Senha: ")

    resultado = login_inseguro(conexao, user, pwd)
    if resultado:
        print(f"[+] Login realizado como: {resultado[1]}")
    else:
        print("[-] Credenciais inválidas.")
