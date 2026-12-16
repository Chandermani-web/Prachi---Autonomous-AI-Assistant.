from django.contrib import admin
from django.urls import include, path

from assistant.views import health

urlpatterns = [path("admin/", admin.site.urls), path("accounts/", include("accounts.urls")), path("integrations/", include("integrations.urls")), path("", include("assistant.urls")), path("health/", health, name="health")]
