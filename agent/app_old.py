import sqlite3

def fazer_login(usuario, senha):
    conexao =  sqlite3.connect('banco de dados.db')
    cursor = conexao.cursor()

    query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"

    cursor.execute(query)
    resultado =  cursor.fetchone()
    conexao.close()

    if resultado:
            return "Acesso Permitido!" 
    else:
          return "Acesso Negado."



          python

          
import sqlite3

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco de dados.db')
    cursor = conexao.cursor()

    # Parâmetros bindados: o ? é preenchido seguramente pela lib sqlite3
    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"

    cursor.execute(query, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso Permitido!"
    else:
        return "Acesso Negado."