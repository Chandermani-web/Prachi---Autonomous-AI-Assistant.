from langchain_core.tools import tool
@tool
def browser_open_page(url: str) -> str:
    """Open a public webpage using Playwright and extract readable text. Only use trusted URLs."""
    from urllib.parse import urlparse
    parsed=urlparse(url)
    if parsed.scheme not in ("http","https") or not parsed.hostname: raise ValueError("Only valid http(s) URLs are allowed")
    if parsed.hostname in ("localhost","127.0.0.1","169.254.169.254"): raise ValueError("Local and metadata addresses are blocked")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser=p.chromium.launch(headless=True)
        try:
            page=browser.new_page(); page.goto(url,wait_until="domcontentloaded",timeout=25000)
            text=page.locator("body").inner_text(timeout=5000)
            return text[:14000]
        finally: browser.close()
browser_tools=[browser_open_page]
