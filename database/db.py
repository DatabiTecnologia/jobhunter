import sqlite3

DB_NAME = "vagas.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def criar_banco():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS vagas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        plataforma TEXT,
        empresa TEXT,
        cargo TEXT,
        localizacao TEXT,
        senioridade TEXT,
        descricao TEXT,
        link TEXT UNIQUE,
        score REAL DEFAULT 0,
        status TEXT DEFAULT 'Nova',
        data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()