import requests
from django.conf import settings
from langchain_core.tools import tool
BASE="https://api.github.com"
def _headers():
    if not settings.GITHUB_TOKEN: raise RuntimeError("GITHUB_TOKEN is not configured")
    return {"Authorization":f"Bearer {settings.GITHUB_TOKEN}","Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2022-11-28"}
@tool
def github_search_repositories(query: str, limit: int=5) -> str:
    """Search public or accessible GitHub repositories by keywords."""
    r=requests.get(BASE+"/search/repositories",params={"q":query,"per_page":max(1,min(limit,10))},headers=_headers(),timeout=20); r.raise_for_status()
    return str([{"name":x["full_name"],"description":x.get("description"),"url":x["html_url"],"stars":x["stargazers_count"]} for x in r.json().get("items",[])])
@tool
def github_list_commits(owner: str, repo: str, limit: int=5) -> str:
    """List recent commits in a GitHub repository."""
    r=requests.get(f"{BASE}/repos/{owner}/{repo}/commits",params={"per_page":max(1,min(limit,20))},headers=_headers(),timeout=20); r.raise_for_status()
    return str([{"sha":x["sha"][:8],"message":x["commit"]["message"],"author":x["commit"]["author"]["name"],"url":x["html_url"]} for x in r.json()])
@tool
def github_get_file(owner: str, repo: str, path: str, branch: str="main") -> str:
    """Read a text file from a GitHub repository."""
    from github import Github
    if not settings.GITHUB_TOKEN: raise RuntimeError("GITHUB_TOKEN is not configured")
    content=Github(settings.GITHUB_TOKEN).get_repo(f"{owner}/{repo}").get_contents(path,ref=branch)
    if isinstance(content,list): return str([x.path for x in content])
    return content.decoded_content.decode("utf-8",errors="replace")[:18000]
github_tools=[github_search_repositories,github_list_commits,github_get_file]
