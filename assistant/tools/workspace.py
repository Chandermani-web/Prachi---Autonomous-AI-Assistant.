from pathlib import Path

from django.conf import settings
from langchain_core.tools import tool

ROOT=Path(settings.WORKSPACE_ROOT).resolve(); ROOT.mkdir(parents=True,exist_ok=True)
def safe_path(path):
    p=(ROOT/path).resolve()
    if p!=ROOT and ROOT not in p.parents: raise ValueError("Path escapes the configured workspace")
    return p
@tool
def workspace_list_files(path: str=".") -> str:
    """List files and folders in the assistant's isolated workspace."""
    p=safe_path(path); p.mkdir(parents=True,exist_ok=True)
    return str([{"name":x.name,"directory":x.is_dir()} for x in p.iterdir()][:100])
@tool
def workspace_read_file(path: str) -> str:
    """Read a UTF-8 text file from the isolated workspace."""
    p=safe_path(path)
    if not p.is_file(): return "File not found"
    return p.read_text(encoding="utf-8",errors="replace")[:20000]
@tool
def workspace_write_file(path: str, content: str) -> str:
    """Create or replace a text file in the isolated workspace."""
    p=safe_path(path); p.parent.mkdir(parents=True,exist_ok=True); p.write_text(content,encoding="utf-8"); return f"Saved {p.relative_to(ROOT)}"
workspace_tools=[workspace_list_files,workspace_read_file,workspace_write_file]
