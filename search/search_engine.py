from tavily import TavilyClient
from config.settings import TAVILY_API_KEY

tavily_client = TavilyClient(api_key=TAVILY_API_KEY)

def search_web(query):
    response = tavily_client.search(query)
    return response