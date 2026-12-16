from django.contrib import admin

from .models import ChatMessage, ChatSession, PendingAction

admin.site.register(ChatSession); admin.site.register(ChatMessage); admin.site.register(PendingAction)
