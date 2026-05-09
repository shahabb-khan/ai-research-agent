import os
from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults

load_dotenv()

def get_search_tool():
    """
    Initializes the Tavily Search API to allow the agent to search the web.
    """
    # Initialize Tavily search and tell it to return the top 3 results
    search_tool = TavilySearchResults(
        max_results=3,
        tavily_api_key=os.getenv("TAVILY_API_KEY")
    )
    return search_tool