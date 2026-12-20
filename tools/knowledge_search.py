"""Search the local IT knowledge base."""

import json

from utils.data_utils import load_json

def search_knowledge(query, max_results=3):
    """
    Search knowledge-base articles using simple keyword matching.
    Returns matching articles and a short status message.
    """
    if not isinstance(query, str) or not query.strip():
        return {"success": False, "message": "Please provide a search question.", "results": []}

    try:
        articles = load_json("knowledge_base.json")
    except (FileNotFoundError, json.JSONDecodeError) as error:
        return {"success": False, "message": f"Could not read the knowledge base: {error}", "results": []}

    query_words = set(query.lower().replace("-", " ").split())
    results = []

    for article in articles:
        searchable_text = " ".join([
            article.get("title", ""),
            article.get("category", ""),
            " ".join(article.get("keywords", [])),
            article.get("content", "")
        ]).lower()

        score = 0
        for word in query_words:
            if len(word) > 2 and word in searchable_text:
                score += 1

        if score > 0:
            results.append((score, article))

    results.sort(key=lambda item: item[0], reverse=True)
    matching_articles = [article for _, article in results[:max_results]]

    if not matching_articles:
        return {
            "success": True,
            "message": "No relevant knowledge-base article was found.",
            "results": []
        }

    return {
        "success": True,
        "message": f"Found {len(matching_articles)} relevant article(s).",
        "results": matching_articles
    }

