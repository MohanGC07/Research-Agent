from tavily import TavilyClient
from config import TAVILY_API_KEY, MAX_SEARCH_RESULTS

# Initialize Tavily client
tavily_client = TavilyClient(api_key=TAVILY_API_KEY)


def search_web(query: str) -> str:
    """
    Perform a web search using Tavily API.
    
    Args:
        query (str): The search query.

    Returns:
        str: Formatted string containing summarized search results.
    """

    if not TAVILY_API_KEY:
        return "Error: Tavily API key not configured."

    try:
        response = tavily_client.search(
            query=query,
            search_depth="advanced",
            max_results=MAX_SEARCH_RESULTS
        )

        results = response.get("results", [])

        if not results:
            return "No results found."

        formatted_results = []

        for idx, result in enumerate(results, start=1):
            title = result.get("title", "No Title")
            content = result.get("content", "No Content")
            url = result.get("url", "No URL")

            formatted_results.append(
                f"{idx}. {title}\n{content}\nSource: {url}\n"
            )

        return "\n".join(formatted_results)

    except Exception as e:
        return f"Search error: {str(e)}"