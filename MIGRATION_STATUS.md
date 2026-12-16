# Migration status

Implemented as Django modules: auth/profile, chat/session persistence, template UI, LangGraph tool-calling, model provider selection, GitHub read tools, Gmail search/read/draft + approval-only send/trash service, browser extraction, Tavily research/jobs/news, read-only PostgreSQL tools, workspace file tools, DOCX/XLSX generation, Google OAuth flow, Celery task scaffold, Redis TLS environment support.

Not claimed as verified: live credentials, Supabase connectivity, Redis connectivity, provider model availability, Google OAuth consent, Gmail scopes, browser runtime installation, Playwright browser binaries, Celery worker execution, and deployment. These require local setup and integration testing. The source bundle did not contain the binary generated DOCX/XLSX content or full README body, so those assets were not copied.

Next steps after unzip: rotate credentials, fill `.env`, install requirements, install Playwright Chromium (`playwright install chromium`), migrate, create superuser, connect Google, and test each integration.
