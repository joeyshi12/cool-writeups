import os
import json
from dataclasses import dataclass

import ollama_client as client

DATA_PATH = "knowledge_base"
DOCUMENT_PATH = f"{DATA_PATH}/ubc-vault/notes"


def main():
    docs = []
    content = {}
    for note in os.listdir(DOCUMENT_PATH):
        with open(f"{DOCUMENT_PATH}/{note}", "r") as f:
            content[note] = f.read()

    embeddings = client.generate_embeddings(list(content.values()))
    data = [
        {"name": note, "embed": embed}
        for note, embed in zip(content.keys(), embeddings)
    ]

    with open(f"{DATA_PATH}/embeddings.json", "w") as f:
        json.dump(data, f)


if __name__ == "__main__":
    main()
