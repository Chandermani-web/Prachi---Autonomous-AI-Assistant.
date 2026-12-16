from .browser import browser_tools
from .documents import document_tools
from .github import github_tools
from .gmail import gmail_tools
from .postgres import postgres_tools
from .research import research_tools
from .workspace import workspace_tools

ALL_TOOLS=github_tools+gmail_tools+browser_tools+research_tools+postgres_tools+workspace_tools+document_tools
