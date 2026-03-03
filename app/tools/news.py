
from ..utils import tav_client

def search_news(query:str):
    response = tav_client.search(query=query, max_results=3, search_depth="basic")
    return [
        {"title": r.get("title", ""), "content": r.get("content", "")}
        for r in response.get("results", [])
        if r.get("title")
    ]