# Operations

## Database

Django manages its own tables using migrations. If using Supabase, use a connection string with URL-encoded credentials and SSL enabled. Supabase pooler transaction mode may not support all session-level features; Django's normal ORM works, but avoid persistent server-side cursors. Keep LangGraph checkpointing separate if you enable it later.

## Redis / Celery

`REDIS_URL` is passed to Celery and Django cache. Use `rediss://` for TLS. Verify the managed Redis provider's CA certificate requirements and Celery's `ssl_cert_reqs` settings. Do not use `ssl_cert_reqs=none` in production.

## Deployment

Set `DEBUG=False`, `SECRET_KEY`, `ALLOWED_HOSTS`, `DATABASE_URL`, `REDIS_URL`; run `collectstatic` and `migrate`; serve via HTTPS using an ASGI/WSGI process manager; run Celery separately. Configure static hosting or WhiteNoise. Use managed secret storage and rotate credentials.
