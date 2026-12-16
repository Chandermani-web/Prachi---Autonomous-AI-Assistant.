from django.conf import settings
from django.db import models


class GoogleCredential(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="google_credential")
    token_json=models.TextField()
    scopes=models.JSONField(default=list,blank=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self): return f"Google credentials for {self.user_id}"
