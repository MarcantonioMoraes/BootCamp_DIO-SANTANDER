
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("lab.db")


def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    """)

    connection.execute(
        "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
        ("admin", "SenhaSegura123!")
    )

    connection.commit()
    connection.close()


def login():
    username = input("Usuário: ")
    password = input("Senha: ")

    connection = sqlite3.connect(DB_PATH)

    # VULNERÁVEL: os dados do usuário são concatenados diretamente no SQL.
    query = (
        f"SELECT * FROM users "
        f"WHERE username = '{username}' "
        f"AND password = '{password}'"
    )

    try:
        result = connection.execute(query).fetchone()

        if result:
            print("Login realizado com sucesso!")
        else:
            print("Usuário ou senha inválidos.")

    except sqlite3.Error as error:
        print(f"Erro no banco de dados: {error}")

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()
    login()
