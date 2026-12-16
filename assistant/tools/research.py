from django.conf import settings
from langchain_core.tools import tool
@tool
def web_research(query: str, max_results: int=6) -> str:
    """Search the web with Tavily and return relevant sources with URLs and snippets."""
    if not settings.TAVILY_API_KEY: raise RuntimeError("TAVILY_API_KEY is not configured")
    from tavily import TavilyClient
    data=TavilyClient(api_key=settings.TAVILY_API_KEY).search(query,search_depth="advanced",max_results=max(1,min(max_results,10)))
    return str([{"title":x.get("title"),"url":x.get("url"),"content":x.get("content")} for x in data.get("results",[])])
@tool
def research_jobs(role: str, country: str="India", remote: bool=True) -> str:
    """Find current job listings for a role; distinguish country eligibility where the source provides it."""
    query=f"{role} jobs {'remote ' if remote else ''}{country} careers hiring"
    return web_research.invoke({"query":query,"max_results":8})
@tool
def research_news(topic: str) -> str:
    """Research recent news on a topic and return source URLs."""
    return web_research.invoke({"query":f"latest news {topic}","max_results":8})
research_tools=[web_research,research_jobs,research_news]
