from pathlib import Path

import environ

BASE_DIR = Path(__file__).resolve().parent.parent
env = environ.Env(DEBUG=(bool, True))
environ.Env.read_env(BASE_DIR / ".env")
SECRET_KEY = env("SECRET_KEY", default="unsafe-dev-only-change-me")
DEBUG = env.bool("DEBUG", default=True)
ALLOWED_HOSTS = env.list("ALLOWED_HOSTS", default=["127.0.0.1", "localhost"])
INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "accounts", "assistant", "integrations",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware", "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware", "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware", "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware", "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{"BACKEND":"django.template.backends.django.DjangoTemplates", "DIRS":[BASE_DIR/"templates"], "APP_DIRS":True,
 "OPTIONS":{"context_processors":["django.template.context_processors.request", "django.contrib.auth.context_processors.auth", "django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"
DATABASE_URL = env("DATABASE_URL", default="")
if DATABASE_URL:
    DATABASES = {"default": env.db("DATABASE_URL")}
    DATABASES["default"].setdefault("CONN_MAX_AGE", 60)
    if env("PGSSLMODE", default="require"):
        DATABASES["default"].setdefault("OPTIONS", {})["sslmode"] = env("PGSSLMODE", default="require")
else:
    DATABASES = {"default":{"ENGINE":"django.db.backends.sqlite3", "NAME":BASE_DIR/"db.sqlite3"}}
AUTH_PASSWORD_VALIDATORS = [
 {"NAME":"django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
 {"NAME":"django.contrib.auth.password_validation.MinimumLengthValidator"},
 {"NAME":"django.contrib.auth.password_validation.CommonPasswordValidator"},
 {"NAME":"django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE="en-us"; TIME_ZONE="Asia/Kolkata"; USE_I18N=True; USE_TZ=True
STATIC_URL="static/"; STATIC_ROOT=BASE_DIR/"staticfiles"; STATICFILES_DIRS=[BASE_DIR/"static"]
MEDIA_URL="/media/"; MEDIA_ROOT=BASE_DIR/"media"
DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
LOGIN_URL="/accounts/login/"; LOGIN_REDIRECT_URL="/"; LOGOUT_REDIRECT_URL="/accounts/login/"
SESSION_COOKIE_HTTPONLY=True; CSRF_COOKIE_HTTPONLY=False; SECURE_CONTENT_TYPE_NOSNIFF=True; X_FRAME_OPTIONS="DENY"
if not DEBUG:
    SECURE_SSL_REDIRECT=True; SESSION_COOKIE_SECURE=True; CSRF_COOKIE_SECURE=True
    SECURE_HSTS_SECONDS=31536000; SECURE_HSTS_INCLUDE_SUBDOMAINS=True; SECURE_HSTS_PRELOAD=True
REDIS_URL=env("REDIS_URL", default="redis://127.0.0.1:6379/0")
CELERY_BROKER_URL=REDIS_URL; CELERY_RESULT_BACKEND=REDIS_URL
CELERY_TASK_TRACK_STARTED=True; CELERY_TASK_TIME_LIMIT=300; CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP=True
CACHE_URL=REDIS_URL
CACHES={"default":{"BACKEND":"django.core.cache.backends.redis.RedisCache", "LOCATION":CACHE_URL}}
EMAIL_BACKEND="django.core.mail.backends.console.EmailBackend"
OPENROUTER_API_KEY=env("OPENROUTER_API_KEY", default=""); OPENROUTER_CHAT_MODEL=env("OPENROUTER_CHAT_MODEL", default="nvidia/nemotron-3-ultra-550b-a55b:free")
OPENROUTER_FALLBACK_API_KEY=env("OPENROUTER_FALLBACK_API_KEY", default="")
GROQ_API_KEY=env("GROQ_API_KEY", default=""); GROQ_MODEL=env("GROQ_MODEL", default="openai/gpt-oss-120b")
MISTRAL_API_KEY=env("MISTRAL_API_KEY", default=""); MISTRAL_MODEL=env("MISTRAL_MODEL", default="mistral-small-latest")
HUGGINGFACE_API_KEY=env("HUGGINGFACE_API_KEY", default=""); HUGGINGFACE_EMBEDDING_MODEL=env("HUGGINGFACE_EMBEDDING_MODEL", default="sentence-transformers/all-MiniLM-L6-v2")
TAVILY_API_KEY=env("TAVILY_API_KEY", default=""); GITHUB_TOKEN=env("GITHUB_TOKEN", default="")
GOOGLE_CLIENT_ID=env("GOOGLE_CLIENT_ID", default=""); GOOGLE_CLIENT_SECRET=env("GOOGLE_CLIENT_SECRET", default="")
GOOGLE_REDIRECT_URI=env("GOOGLE_REDIRECT_URI", default="http://localhost:8000/integrations/google/callback/")
GOOGLE_REFRESH_TOKEN=env("GOOGLE_REFRESH_TOKEN", default=""); GOOGLE_TOKEN_JSON=env("GOOGLE_TOKEN_JSON", default="")
GMAIL_ENABLED=env.bool("GMAIL_ENABLED", default=False)
WORKSPACE_ROOT=env("WORKSPACE_ROOT", default=str(BASE_DIR/"workspace"))
