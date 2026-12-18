"""LABORATÓRIO: demonstra um login com consulta SQL parametrizada.
Use apenas na sua máquina, para estudo. Não reutilize este exemplo sem revisão.
"""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE usuarios (nome TEXT, senha TEXT)")
db.execute("INSERT INTO usuarios VALUES ('aluno', 'senha-de-teste')")

nome = input("Usuário: ")
senha = input("Senha: ")

# Consulta parametrizada: entradas são tratadas como dados, não como SQL
sql = "SELECT nome FROM usuarios WHERE nome = ? AND senha = ?"
resultado = db.execute(sql, (nome, senha)).fetchone()

print("Login aceito" if resultado else "Login recusado")
