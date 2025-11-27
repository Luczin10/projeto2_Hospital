import sqlite3 

conexao = sqlite3.connect("hospital.db")
cursor = conexao.cursor()
cursor.execute("SELECT nome, cidade FROM pacientes WHERE cidade = 'São Paulo'")
print(cursor.fetchall())












