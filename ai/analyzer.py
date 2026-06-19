def analisar_vaga(texto):

    texto = texto.lower()

    categorias = {
        "BI / Analytics": ["power bi", "dashboard", "bi", "business intelligence"],
        "Data Analyst": ["analyst", "analysis", "sql"],
        "Data Scientist": ["machine learning", "data scientist", "model", "python"],
        "Data Engineer": ["etl", "pipeline", "spark", "airflow"],
    }

    resultado = []

    for categoria, termos in categorias.items():

        for termo in termos:

            if termo in texto:
                resultado.append(categoria)
                break

    return list(set(resultado))