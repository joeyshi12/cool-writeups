import json
import heapq
import numpy as np

import ollama_client as client


def main():
    with open("knowledge_base/embeddings.json", "r") as f:
        data = json.load(f)

    k = 5
    while True:
        query = input("Search query: ")
        query_embed = np.array(client.generate_embeddings([query])[0])

        top_k = []
        for item in data:
            embed = np.array(item["embed"])
            similarity = np.dot(query_embed, embed) / (np.linalg.norm(query_embed) * np.linalg.norm(embed))
            heapq.heappush(top_k, (similarity, item["name"]))
            if len(top_k) > k:
                heapq.heappop(top_k)

        for _, note in top_k:
            print(note)

        print()


if __name__ == "__main__":
    main()
