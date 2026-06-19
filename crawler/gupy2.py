import requests
from bs4 import BeautifulSoup

def fetch_gupy_jobs(keywords):
    """Busca vagas no Gupy para as palavras-chave fornecidas."""
    results = []
    # O Gupy usa URLs como: https://candidate.gupy.io/api/public/external/v1/job-boards/1502/jobs?page=1&limit=15&filters=%5B%5D&q=python
    # Vamos tentar buscar com a query direta
    base_url = "https://candidate.gupy.io/api/public/external/v1/job-boards/1502/jobs"
    
    for keyword in keywords:
        print(f"Buscando por: {keyword}")
        params = {
            'page': 1,
            'limit': 50,
            'filters': '[]',
            'q': keyword
        }
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept-Language': 'pt-BR,pt;q=0.9,en;q=0.8',
        }
        
        try:
            response = requests.get(base_url, params=params, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                jobs = data.get('jobs', [])
                for job in jobs:
                    # Extrair informações relevantes
                    # A estrutura do JSON é:
                    # { id, title, publishedDate, location, ... }
                    # A URL da vaga está em attributes['shareUrl'] ou similar, mas aqui temos apenas a lista plana.
                    # Para o Gupy, a URL completa geralmente é montada com a slug da empresa e o ID.
                    # Vamos usar o que temos na resposta.
                    # O 'id' pode ser usado para formar a URL se soubermos a slug da empresa.
                    # Vamos pegar o título, data, localização e o link de candidatura se disponível.
                    
                    # Tentativa 1: Verificar se tem 'shareUrl' ou similar
                    # Pela estrutura do Gupy, a vaga é retornada de forma simples.
                    # Vamos verificar se a API retorna o link direto.
                    
                    # A API retorna uma lista de 'jobs'. Cada job tem 'attributes'.
                    # Vamos verificar os campos disponíveis na resposta de exemplo:
                    # 'id', 'title', 'publishedDate', 'location', 'salaryRange'...
                    
                    # Para obter o link, precisamos da slug da empresa.
                    # Podemos tentar inferir ou usar a estrutura padrão: candidate.gupy.io/jobs/{slug}/{id}
                    # Mas não temos a slug aqui.
                    # No entanto, a função 'fetch_gupy_jobs' é chamada com 'keywords'.
                    # Se a plataforma tiver uma página de carreiras, teremos o link.
                    
                    # Vamos retornar o máximo possível com a estrutura atual.
                    # O 'location' pode ser um objeto.
                    
                    location_info = job.get('location', {})
                    location_str = location_info.get('city', '') + ', ' + location_info.get('country', '') if location_info else ''
                    
                    job_data = {
                        'id': job['id'],
                        'title': job['title'],
                        'publishedDate': job['publishedDate'],
                        'location': location_str,
                        'source': 'gupy',
                        'keyword': keyword
                    }
                    results.append(job_data)
            else:
                print(f"Erro ao buscar no Gupy para {keyword}: {response.status_code}")
        except Exception as e:
            print(f"Erro ao buscar no Gupy para {keyword}: {e}")
            
    return results