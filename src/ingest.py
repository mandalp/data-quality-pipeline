import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def fetch_users(base_url=BASE_URL):
    url = f"{base_url}/users"
    response = requests.get(url)
    response.raise_for_status()
    return response.json()