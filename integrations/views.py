import json

from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow

from .models import GoogleCredential

SCOPES=["https://www.googleapis.com/auth/gmail.readonly","https://www.googleapis.com/auth/gmail.compose","https://www.googleapis.com/auth/gmail.modify"]
def _client_config():
    return {"web":{"client_id":settings.GOOGLE_CLIENT_ID,"client_secret":settings.GOOGLE_CLIENT_SECRET,"auth_uri":"https://accounts.google.com/o/oauth2/auth","token_uri":"https://oauth2.googleapis.com/token","redirect_uris":[settings.GOOGLE_REDIRECT_URI]}}
@login_required
def google_connect(request):
    if not settings.GOOGLE_CLIENT_ID or not settings.GOOGLE_CLIENT_SECRET:
        messages.error(request,"Set GOOGLE_CLIENT_ID and GOOGLE_CLIENT_SECRET first."); return redirect("dashboard")
    flow=Flow.from_client_config(_client_config(),scopes=SCOPES,redirect_uri=settings.GOOGLE_REDIRECT_URI)
    url,state=flow.authorization_url(access_type="offline",include_granted_scopes="true",prompt="consent")
    request.session["google_oauth_state"]=state
    return redirect(url)
@login_required
def google_callback(request):
    state=request.session.get("google_oauth_state")
    if not state or request.GET.get("state")!=state: return HttpResponseBadRequest("Invalid OAuth state")
    flow=Flow.from_client_config(_client_config(),scopes=SCOPES,state=state,redirect_uri=settings.GOOGLE_REDIRECT_URI)
    flow.fetch_token(authorization_response=request.build_absolute_uri())
    GoogleCredential.objects.update_or_create(user=request.user,defaults={"token_json":flow.credentials.to_json(),"scopes":SCOPES})
    messages.success(request,"Google account connected.")
    return redirect("dashboard")
