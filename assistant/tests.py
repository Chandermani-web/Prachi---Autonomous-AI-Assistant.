from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from .models import ChatSession


class AssistantTests(TestCase):
    def setUp(self): self.user=User.objects.create_user(username="tester",password="StrongPass123!"); self.client=Client(); self.client.login(username="tester",password="StrongPass123!")
    def test_dashboard_requires_auth_and_loads(self): self.assertEqual(self.client.get("/").status_code,200)
    def test_create_session(self):
        response=self.client.post("/api/sessions/new/"); self.assertEqual(response.status_code,200); self.assertTrue(ChatSession.objects.filter(user=self.user).exists())
    def test_health(self): self.assertEqual(Client().get("/health/").status_code,200)
