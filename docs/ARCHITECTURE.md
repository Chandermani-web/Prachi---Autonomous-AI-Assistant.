# Architecture & source mapping

| Original Node module | Django/Python destination |
|---|---|
| `src/main.js`, Express routes/controllers | `config/urls.py`, `assistant/views.py`, `accounts/views.py` |
| `src/agent/assistant.agent.js` | `assistant/agent.py` using LangGraph ReAct |
| `src/lib/llm/llm.config.js` | `config/settings.py` |
| `src/lib/llm/llm.orchestrator.js` | `assistant/llm.py` |
| `src/tools/github/*` | `assistant/tools/github.py` |
| `src/tools/gmail/*` | `assistant/tools/gmail.py` + `integrations/` |
| `src/tools/browser/*` | `assistant/tools/browser.py` |
| `src/tools/research/*` | `assistant/tools/research.py` |
| `src/tools/postgres/*` | `assistant/tools/postgres.py` |
| `src/tools/filesystem/*` | `assistant/tools/workspace.py` |
| `src/tools/documents/*` | `assistant/tools/documents.py` |
| BullMQ email workers | `assistant/tasks.py` with Celery/Redis |
| user/profile/session services | Django auth, `accounts/Profile`, `assistant/ChatSession` |
| static frontend | Django templates + `static/` |

## Execution flow

1. Browser posts a CSRF-protected message to Django.
2. Django stores user and assistant messages in PostgreSQL.
3. LangGraph receives bounded conversation history and chooses from the registered Python tools.
4. Tools call providers through server-side credentials; no API key reaches the browser.
5. The final assistant response is stored and returned to the template UI.
6. Long-running research can be dispatched to Celery.

## Safety boundaries

- Gmail tools exposed to the agent can search, read, and create drafts. Sending and trashing are deliberately excluded from agent tool list; they are only callable through an authenticated, explicit approval endpoint.
- SQL tool accepts one SELECT/WITH/EXPLAIN statement and runs it in a read-only transaction. For production, use a separate database role with SELECT-only grants.
- Workspace paths are resolved and checked to prevent traversal outside the workspace root.
- Browser tool rejects non-HTTP(S), localhost, and cloud metadata hostnames. For production add DNS/IP resolution checks and outbound network egress controls to prevent SSRF.
- The agent can still make mistakes. Tool outputs and web content are treated as untrusted prompt data.
