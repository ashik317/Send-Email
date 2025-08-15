# emails/tasks.py
from celery import shared_task
from django.utils import timezone
from .models import OutgoingEmail, EmailStatus
from .utils import send_email_now

@shared_task(bind=True, autoretry_for=(Exception,), retry_backoff=True, max_retries=5)
def send_email_task(self, email_id):
    email = OutgoingEmail.objects.get(id=email_id)
    try:
        email.status = EmailStatus.SENDING
        email.save(update_fields=["status"])

        send_email_now(
            subject=email.subject,
            text_body=email.text_body,
            html_body=email.html_body,
            to=email.to,
            cc=email.cc,
            bcc=email.bcc,
            attachments=email.attachments,
        )

        email.status = EmailStatus.SENT
        email.sent_at = timezone.now()
        email.error_message = ""
    except Exception as e:
        email.status = EmailStatus.FAILED
        email.error_message = str(e)
        raise
    finally:
        email.save()
