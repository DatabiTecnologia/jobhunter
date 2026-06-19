import requests
from ai.score import calcular_score
from database.db import get_connection
from ai.analyzer import analisar_vaga


URL = "https://remotive.com/api/remote-jobs"


KEYWORDS = [
    "data",
    "bi",
    "analytics",
    "sql",
    "python",
    "business intelligence"
]


def buscar():

    response = requests.get(URL, timeout=30)
    data = response.json()

    vagas = []

    for job in data["jobs"]:

        score, skills = calcular_score(vaga["descricao"])
        categoria = analisar_vaga(vaga["descricao"])

        titulo = job["title"].lower()

        if any(k in titulo for k in KEYWORDS):

            vagas.append({
                "empresa": job["company_name"],
                "cargo": job["title"],
                "localizacao": job["candidate_required_location"],
                "descricao": job["description"],
                "link": job["url"]
            })

    return vagas


def salvar(vagas):

    conn = get_connection()
    cursor = conn.cursor()

    for v in vagas:

        score, skills = calcular_score(v["descricao"])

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
            "Remotive",
            v["empresa"],
            v["cargo"],
            v["localizacao"],
            v["descricao"],
            v["link"],
            score
        ))

        print(v["cargo"], "-", score)

    conn.commit()
    conn.close()


def run():

    print("Buscando vagas Remotive...")

    vagas = buscar()

    print(f"{len(vagas)} vagas encontradas")

    salvar(vagas)

    print("Finalizado.")


if __name__ == "__main__":
    run()