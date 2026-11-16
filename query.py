import heapq
import json

import numpy as np
import requests

BASE_URL = "http://localhost:11434"


def generate_embeddings(input_list: list[str]) -> list[list[float]]:
    data = {"model": "nomic-embed-text", "input": input_list}
    response = requests.post(f"{BASE_URL}/api/embed", data=json.dumps(data))
    body = response.json()
    return body["embeddings"]


def main():
    embeddings = []
    with open("knowledge_base/embeddings.jsonl", "r") as f:
        f.readline()
        for line in f:
            embeddings.append(json.loads(line))

    k = 10
    while True:
        query = input("Search query: ")
        query_embed = np.array(generate_embeddings([query])[0])

        top_k = []
        for item in embeddings:
            embed = np.array(item["vector"])
            similarity = np.dot(query_embed, embed) / (
                np.linalg.norm(query_embed) * np.linalg.norm(embed)
            )
            heapq.heappush(top_k, (similarity, item["path"]))
            if len(top_k) > k:
                heapq.heappop(top_k)

        for _, path in top_k:
            print(path.split("/")[-1])

        print()


if __name__ == "__main__":
    main()
