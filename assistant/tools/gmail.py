import base64
from contextvars import ContextVar
from email.mime.text import MIMEText

from django.conf import settings
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from langchain_core.tools import tool

from integrations.models import GoogleCredential

_CURRENT_USER_ID = ContextVar("astra_current_user_id", default=None)
def set_current_user_id(user_id):
    return _CURRENT_USER_ID.set(user_id)
def reset_current_user_id(token):
    _CURRENT_USER_ID.reset(token)

def _service(user_id=None):
    user_id = user_id or _CURRENT_USER_ID.get()
    if not user_id: raise RuntimeError("No authenticated user context is available")
    if not settings.GMAIL_ENABLED: raise RuntimeError("Gmail integration is disabled; set GMAIL_ENABLED=True")
    row=GoogleCredential.objects.filter(user_id=user_id).first()
    if not row: raise RuntimeError("Connect Google from Integrations before using Gmail")
    creds=Credentials.from_authorized_user_info(__import__('json').loads(row.token_json))
    return build("gmail","v1",credentials=creds,cache_discovery=False)
@tool
def gmail_search(query: str, max_results: int=10) -> str:
    """Search the connected user's Gmail. Use Gmail search syntax; returns IDs, senders, subjects and dates."""
    svc=_service(); data=svc.users().messages().list(userId="me",q=query,maxResults=max(1,min(max_results,20))).execute(); out=[]
    for m in data.get("messages",[]):
        msg=svc.users().messages().get(userId="me",id=m["id"],format="metadata",metadataHeaders=["From","Subject","Date"]).execute()
        h={x["name"].lower():x["value"] for x in msg.get("payload",{}).get("headers",[])}
        out.append({"id":m["id"],"from":h.get("from"),"subject":h.get("subject"),"date":h.get("date"),"snippet":msg.get("snippet")})
    return str(out)
@tool
def gmail_read(message_id: str) -> str:
    """Read a Gmail message by message ID."""
    svc=_service(); msg=svc.users().messages().get(userId="me",id=message_id,format="full").execute()
    payload=msg.get("payload",{}); headers={x["name"]:x["value"] for x in payload.get("headers",[])}
    def body(part):
        if part.get("mimeType","").startswith("text/") and part.get("body",{}).get("data"):
            return base64.urlsafe_b64decode(part["body"]["data"]+"===").decode(errors="replace")
        return "\n".join(body(p) for p in part.get("parts",[]))
    return str({"headers":headers,"body":body(payload)[:12000]})
@tool
def gmail_create_draft(to: str, subject: str, body: str) -> str:
    """Create a Gmail draft (does not send it)."""
    svc=_service(); mime=MIMEText(body); mime["to"]=to; mime["subject"]=subject
    raw=base64.urlsafe_b64encode(mime.as_bytes()).decode()
    result=svc.users().drafts().create(userId="me",body={"message":{"raw":raw}}).execute()
    return f"Draft created: {result.get('id')}"
# Send/trash are deliberately NOT exposed as agent tools. Use approval-gated service functions from the UI.
def execute_approved_action(user_id, action, payload):
    svc=_service(user_id)
    if action=="send_email":
        mime=MIMEText(payload["body"]); mime["to"]=payload["to"]; mime["subject"]=payload["subject"]
        raw=base64.urlsafe_b64encode(mime.as_bytes()).decode()
        return svc.users().messages().send(userId="me",body={"raw":raw}).execute().get("id")
    if action=="trash_email": return svc.users().messages().trash(userId="me",id=payload["message_id"]).execute().get("id")
    raise ValueError("Unsupported approval action")
gmail_tools=[gmail_search,gmail_read,gmail_create_draft]
