from celery import shared_task
@shared_task(bind=True,autoretry_for=(Exception,),retry_backoff=True,max_retries=3)
def run_background_research(self, query):
    from .tools.research import web_research
    return web_research.invoke({"query":query,"max_results":8})
@shared_task
def cleanup_old_pending_actions():
    from django.utils import timezone
    from datetime import timedelta
    from .models import PendingAction
    PendingAction.objects.filter(approved__isnull=True,created_at__lt=timezone.now()-timedelta(days=7)).delete()
