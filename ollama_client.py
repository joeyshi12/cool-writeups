import json
import requests

BASE_URL = "http://localhost:11434"

def generate_embeddings(input_list: list[str]) -> list[list[float]]:
    data = { "model": "nomic-embed-text", "input": input_list }
    response = requests.post(f"{BASE_URL}/api/embed", data=json.dumps(data))
    body = response.json()
    return body["embeddings"]
