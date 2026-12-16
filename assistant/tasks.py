from datetime import timedelta

from celery import shared_task
from django.utils import timezone

from .models import PendingAction
from .tools.research import web_research


@shared_task(bind=True,autoretry_for=(Exception,),retry_backoff=True,max_retries=3)
def run_background_research(self, query):
    return web_research.invoke({"query":query,"max_results":8})
@shared_task
def cleanup_old_pending_actions():
    PendingAction.objects.filter(approved__isnull=True,created_at__lt=timezone.now()-timedelta(days=7)).delete()
