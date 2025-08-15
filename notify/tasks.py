# notify/tasks.py
from celery import shared_task
from django.utils import timezone

from emails.utils import send_email_now
from .models import Notification, Channel
from .services.whatsapp import send_whatsapp_text
# (you can import your email sender, sms sender, push, etc.)

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=5)
def send_notification_task(nid: int):
    n = Notification.objects.get(id=nid)
    try:
        if n.channel == Channel.WHATSAPP:
            send_whatsapp_text(n.to, n.text)
        elif n.channel == Channel.EMAIL:
            # call your existing email sender
            send_email_now(n.subject, n.text, n.html, n.to)
        # add SMS / PUSH handlers similarly
        n.status = "SENT"
        n.sent_at = timezone.now()
        n.error = ""
    except Exception as e:
        n.status = "FAILED"
        n.error = str(e)
        raise
    finally:
        n.save()
