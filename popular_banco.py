from ai.score import calcular_score
from database.db import get_connection

vagas = [

    (
        "InfoJobs",
        "Empresa XPTO",
        "BI Developer",
        "Remoto",
        """
        Power BI
        SQL
        Python
        ETL
        Dashboard
        """
    ),

    (
        "Gupy",
        "Empresa ABC",
        "Analytics Engineer",
        "Rio de Janeiro",
        """
        Python
        SQL
        Docker
        Analytics
        """
    )

]

conn = get_connection()

cursor = conn.cursor()

for vaga in vagas:

    score = calcular_score(vaga[4])

    cursor.execute("""
    INSERT OR IGNORE INTO vagas
    (
        plataforma,
        empresa,
        cargo,
        localizacao,
        descricao,
        link,
        score
    )
    VALUES
    (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        vaga[0],
        vaga[1],
        vaga[2],
        vaga[3],
        vaga[4],
        f"https://teste.com/{vaga[1]}",
        score
    ))

conn.commit()
conn.close()

print("Dados inseridos.")