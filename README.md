# semantic-search-from-scratch

This is a bare bones implementation of semantic search from scratch.
The full writeup is in [embeddings.ipynb](notebooks/embeddings.ipynb).

## Demo queries

```
$ python3 query.py
Search query: Graph theory proof
math443 Thm 10.13.md
math443 HW2 P7.md
math443 Thm 6.9.md
math443 Thm 10.8 Brooks.md
math443 Thm 10.12 Vizing.md

Search query: SQL syntax
SQL Set Operations.md
SQL Joins.md
SQL Triggers.md
SQL Views.md
SQL Nested Queries.md

Search query: DNS query logic
DNS Recursive Search.md
Resource Records.md
DNS Query Decode.md
DNS Iterative Search.md
Domain Name System.md
```

## Breakdown

To perform semantic search, each search document has to have an embedding associated to it,
which is a vector that encodes meaning to the contents of the document.

> I'm not an expert on this part, so look up [vector embedding](https://search.brave.com/search?q=vector+embedding)
> if you want to read more about it.

Once we have embeddings for all the documents, we can [measure similarity](https://en.wikipedia.org/wiki/Similarity_measure)
from a user query embedding to each document and take the top 10 to represent the closest matches.

I am using my university notes to act as search documents for this demonstration.
To generate the embeddings, I run the `nomic-embed-text` model through `ollama`
and then call the [generate-embeddings API](https://ollama.readthedocs.io/en/api/#generate-embeddings).
In [embeddings.ipynb](notebooks/embeddings.ipynb), I persist each note and embedding pair in `embeddings.jsonl`.
Finally, in [query.py](query.py), I take user queries, generate their embeddings and find search documents
with the top 5 highest cosine similarity scores to the query.

## Ollama setup

1. Download and install [Ollama](https://ollama.com/).
2. Use the CLI to pull the embedding model
    ```sh
    ollama pull nomic-embed-text
    ```
3. Start the Ollama server locally
    ```sh
    ollama serve
    ```
