import json, uuid
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from django.utils import timezone
from .models import ChatSession, ChatMessage, PendingAction

def health(request): return JsonResponse({"status":"ok","service":"astra-django"})
@login_required
def dashboard(request):
    sessions=request.user.chat_sessions.all()[:30]
    current=None
    sid=request.GET.get("session")
    if sid:
        current=ChatSession.objects.filter(user=request.user,id=sid).first()
    return render(request,"assistant/dashboard.html",{"sessions":sessions,"current":current,"messages":current.messages.all() if current else []})
@login_required
@require_POST
def new_session(request):
    s=ChatSession.objects.create(user=request.user)
    return JsonResponse({"session_id":str(s.id)})
@login_required
@require_POST
def chat(request):
    try: data=json.loads(request.body or "{}")
    except json.JSONDecodeError: return JsonResponse({"error":"Invalid JSON"},status=400)
    message=(data.get("message") or "").strip(); sid=data.get("session_id")
    if not message: return JsonResponse({"error":"Message is required"},status=400)
    if len(message)>12000: return JsonResponse({"error":"Message is too long"},status=400)
    session=ChatSession.objects.filter(user=request.user,id=sid).first() if sid else None
    if not session: session=ChatSession.objects.create(user=request.user,title=message[:70])
    elif session.title == "New conversation": session.title=message[:70]; session.save(update_fields=["title"])
    ChatMessage.objects.create(session=session,role="user",content=message)
    history=[{"role":m.role,"content":m.content} for m in session.messages.exclude(role="tool").order_by("created_at")[:30]]
    try:
        from .agent import get_agent
        from .tools.gmail import set_current_user_id, reset_current_user_id
        user_context_token=set_current_user_id(request.user.id)
        try:
            result=get_agent().invoke({"messages":history},config={"configurable":{"thread_id":str(session.id)},"recursion_limit":18})
        finally:
            reset_current_user_id(user_context_token)
        last=result["messages"][-1]
        answer=last.content if isinstance(last.content,str) else "\n".join(x.get("text","") for x in last.content if isinstance(x,dict))
        answer=answer or "I completed the request, but no text response was returned."
    except Exception as exc:
        answer=f"I couldn't complete that request: {str(exc)}"
    ChatMessage.objects.create(session=session,role="assistant",content=answer)
    session.updated_at=timezone.now(); session.save(update_fields=["updated_at"])
    return JsonResponse({"session_id":str(session.id),"response":answer})
@login_required
@require_POST
def approve_action(request, action_id):
    action=get_object_or_404(PendingAction,id=action_id,user=request.user,approved__isnull=True)
    try: data=json.loads(request.body or "{}")
    except json.JSONDecodeError: return JsonResponse({"error":"Invalid JSON"},status=400)
    approved=data.get("approved")
    if not isinstance(approved,bool): return JsonResponse({"error":"approved must be boolean"},status=400)
    action.approved=approved; action.save(update_fields=["approved"])
    if not approved: return JsonResponse({"status":"rejected"})
    try:
        from .tools.gmail import execute_approved_action
        result=execute_approved_action(request.user.id,action.action,action.payload)
        action.executed_at=timezone.now(); action.save(update_fields=["executed_at"])
        return JsonResponse({"status":"executed","result_id":result})
    except Exception as exc: return JsonResponse({"error":str(exc)},status=502)
