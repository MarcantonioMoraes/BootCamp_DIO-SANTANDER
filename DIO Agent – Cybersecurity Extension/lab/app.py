 
import getpass
import hashlib
import hmac
import json
import pathlib
import secrets
import sqlite3
import warnings

CREDENTIALS_PATH = pathlib.Path(__file__).with_name("credentials.json")


def load_credentials():
    if not CREDENTIALS_PATH.exists():
        raise FileNotFoundError(
            "Crie o arquivo lab/credentials.json."
        )

    
    data = json.loads(
        CREDENTIALS_PATH.read_text(encoding="utf-8")
    )

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        raise ValueError("Usuário e senha devem ser preenchidos.")

    return username.strip(), password



DB_PATH = pathlib.Path(__file__).with_name("lab.db")

def hash_password(password, salt=None):
    if salt is None:
        salt = secrets.token_bytes(16)

    password_hash = hashlib.scrypt(
        password.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return salt, password_hash



def initialize_database():
    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password_salt BLOB NOT NULL,
                    password_hash BLOB NOT NULL
                )
            """)

        admin_exists = connection.execute(
            "SELECT 1 FROM users WHERE username = ?",
            ("username",),
        ).fetchone()

        if not admin_exists:
            username, initial_password = load_credentials()

            salt, password_hash = hash_password(initial_password)
            connection.execute(
                """
                    INSERT INTO users (username, password_salt, password_hash)
                    VALUES (?, ?, ?)
                    """,
                (username, salt, password_hash),
            )

        connection.commit()
    finally:
        connection.close()


def login():
    username = input("Usuário: ")

    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            password = getpass.getpass("Senha: ")
    except (getpass.GetPassWarning, OSError):
        print("Não foi possível ler a senha com segurança. Use um terminal interativo.")
        return

    try:
        connection = sqlite3.connect(DB_PATH)
        try:
            user = connection.execute(
                """
                    SELECT password_salt, password_hash
                    FROM users
                    WHERE username = ?
                    """,
                (username,),
            ).fetchone()
        finally:
            connection.close()
    except sqlite3.Error:
        print("Não foi possível processar o login.")
        return

    if user is not None:
        salt, stored_hash = user
        _, candidate_hash = hash_password(password, salt)
        if hmac.compare_digest(candidate_hash, stored_hash):
            print("Login realizado com sucesso!")
            return

    print("Usuário ou senha inválidos.")


if __name__ == "__main__":
    initialize_database()
    login()