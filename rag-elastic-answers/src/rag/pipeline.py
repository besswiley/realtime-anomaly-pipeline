from .retrieval import retrieve_hybrid

def answer(query: str):
    docs = retrieve_hybrid(query)
    # Placeholder: just echo top doc title/snippet
    return {"query": query, "hits": [d for d in docs][:3]}
