from typing import Any, Dict, List

try:
    from ddgs import DDGS
except ImportError:
    DDGS = None


def search(query: str, max_results: int = 5) -> List[Dict[str, Any]]:
    if DDGS is None:
        raise RuntimeError(
            "ddgs package is required for search. Install it with: pip install ddgs"
        )
    with DDGS() as dgs:
        result = dgs.text(query=query, max_results=max_results)
    return list(result)
