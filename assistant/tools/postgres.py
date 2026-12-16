import re
from django.conf import settings
from langchain_core.tools import tool
@tool
def postgres_list_tables(schema: str="public") -> str:
    """List table names in a PostgreSQL schema."""
    from django.db import connection
    with connection.cursor() as c:
        c.execute("SELECT table_name FROM information_schema.tables WHERE table_schema=%s ORDER BY table_name",[schema]); return str([r[0] for r in c.fetchall()])
@tool
def postgres_describe_table(table: str, schema: str="public") -> str:
    """Describe columns and data types for a PostgreSQL table."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",table+""): raise ValueError("Invalid table")
    from django.db import connection
    with connection.cursor() as c:
        c.execute("SELECT column_name,data_type,is_nullable FROM information_schema.columns WHERE table_schema=%s AND table_name=%s ORDER BY ordinal_position",[schema,table]); return str(c.fetchall())
@tool
def postgres_readonly_query(query: str) -> str:
    """Run one read-only SELECT/WITH query (maximum 100 rows) against the configured database."""
    q=query.strip().rstrip(";")
    if not re.match(r"^(SELECT|WITH|EXPLAIN)\b",q,re.I) or ";" in q or re.search(r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|GRANT|REVOKE)\b",q,re.I): return "Only a single read-only query is allowed."
    from django.db import connection, transaction
    with transaction.atomic():
        with connection.cursor() as c:
            c.execute("SET TRANSACTION READ ONLY"); c.execute(q); cols=[d[0] for d in c.description or []]; rows=c.fetchmany(100)
            return str([dict(zip(cols,row)) for row in rows])
postgres_tools=[postgres_list_tables,postgres_describe_table,postgres_readonly_query]
