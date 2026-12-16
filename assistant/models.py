import uuid

from django.conf import settings
from django.db import models


class ChatSession(models.Model):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="chat_sessions")
    title=models.CharField(max_length=180,default="New conversation")
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: ordering=["-updated_at"]
class ChatMessage(models.Model):
    ROLE_CHOICES=[("user","User"),("assistant","Assistant"),("tool","Tool")]
    session=models.ForeignKey(ChatSession,on_delete=models.CASCADE,related_name="messages")
    role=models.CharField(max_length=20,choices=ROLE_CHOICES)
    content=models.TextField()
    metadata=models.JSONField(default=dict,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    class Meta: ordering=["created_at"]
class PendingAction(models.Model):
    ACTIONS=[("send_email","Send email"),("trash_email","Move email to trash")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    session=models.ForeignKey(ChatSession,on_delete=models.CASCADE)
    action=models.CharField(max_length=30,choices=ACTIONS)
    payload=models.JSONField(default=dict)
    approved=models.BooleanField(null=True,default=None)
    executed_at=models.DateTimeField(null=True,blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
