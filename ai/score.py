def calcular_score(texto):

    if not texto:
        return 0, []

    texto = texto.lower()

    regras = {
        "data": 15,
        "analyst": 15,
        "analytics": 15,
        "sql": 20,
        "python": 20,
        "power bi": 20,
        "etl": 15,
        "dashboard": 10,
        "machine learning": 25,
        "bi": 15
    }

    score = 0
    skills = []

    for k, v in regras.items():

        if k in texto:
            score += v
            skills.append(k)

    return min(score, 100), skills