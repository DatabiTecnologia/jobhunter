from database.db import get_connection
from ai.score import calcular_score

vagas = [

    {
        "empresa": "Nubank",
        "cargo": "BI Developer",
        "localizacao": "Remoto",
        "descricao": "SQL Python Power BI ETL Dashboard"
    },

    {
        "empresa": "Stone",
        "cargo": "Analytics Engineer",
        "localizacao": "Rio de Janeiro",
        "descricao": "SQL Python Docker Analytics ETL"
    }

]

conn = get_connection()
cursor = conn.cursor()

for vaga in vagas:

    # 🔥 CORREÇÃO PRINCIPAL AQUI
    score, skills = calcular_score(vaga["descricao"])

    cursor.execute("""
    INSERT OR IGNORE INTO vagas (
        plataforma,
        empresa,
        cargo,
        localizacao,
        descricao,
        link,
        score
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """,
    (
        "Teste",
        vaga["empresa"],
        vaga["cargo"],
        vaga["localizacao"],
        vaga["descricao"],
        f"https://teste.com/{vaga['empresa']}",
        score
    ))

    print(f"""
Vaga inserida:
- {vaga['cargo']}
- Score: {score}
- Skills: {skills}
""")

conn.commit()
conn.close()

print("Importado com sucesso")