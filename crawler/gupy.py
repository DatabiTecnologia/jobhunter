import requests

url = "https://portal.api.gupy.io/api/job"

params = {
    "page": 1
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    url,
    params=params,
    headers=headers,
    timeout=30
)

print(response.status_code)
print(response.text[:500])