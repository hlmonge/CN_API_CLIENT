import requests

API_BASE_URL = "https://jsonplaceholder.typicode.com/users"

def obtener_usuarios_api():
    response = requests.get(API_BASE_URL)
    if response.status_code == 200:
        return response.json()
    else:
        return None