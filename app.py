import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

# Remediación 1: Consulta parametrizada contra SQL Injection
@app.route("/usuario")
def obtener_usuario():
    username = request.args.get("username", "")
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))
    return str(cursor.fetchall())

# Remediación 2: Lista de argumentos y shell=False contra Command Injection
@app.route("/ping")
def hacer_ping():
    ip = request.args.get("ip", "")
    resultado = subprocess.check_output(["ping", "-c", "1", ip], shell=False)
    return resultado

if __name__ == "__main__":
    app.run(debug=False)
