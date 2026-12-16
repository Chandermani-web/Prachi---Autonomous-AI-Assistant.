from pathlib import Path
from django.conf import settings
from langchain_core.tools import tool
ROOT=Path(settings.WORKSPACE_ROOT).resolve()/"generated"; ROOT.mkdir(parents=True,exist_ok=True)
@tool
def create_word_document(filename: str, title: str, content: str) -> str:
    """Create a DOCX document in the workspace generated folder."""
    from docx import Document
    name=Path(filename).name
    if not name.lower().endswith(".docx"): name += ".docx"
    path=(ROOT/name).resolve()
    if ROOT not in path.parents: raise ValueError("Invalid filename")
    doc=Document(); doc.add_heading(title,0)
    for para in content.split("\n\n"): doc.add_paragraph(para)
    doc.save(path); return f"Created DOCX: generated/{name}"
@tool
def create_excel_workbook(filename: str, sheet_name: str, csv_rows: str) -> str:
    """Create an XLSX workbook from comma-separated rows (first row is header)."""
    import csv,io
    from openpyxl import Workbook
    name=Path(filename).name
    if not name.lower().endswith(".xlsx"): name += ".xlsx"
    path=(ROOT/name).resolve()
    if ROOT not in path.parents: raise ValueError("Invalid filename")
    wb=Workbook(); ws=wb.active; ws.title=sheet_name[:31]
    for row in csv.reader(io.StringIO(csv_rows)): ws.append(row)
    wb.save(path); return f"Created XLSX: generated/{name}"
document_tools=[create_word_document,create_excel_workbook]
