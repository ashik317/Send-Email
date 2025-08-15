from django.db import models
from django.utils.translation import gettext_lazy as _

class EmailStatus(models.TextChoices):
    QUEUED = "QUEUED", _("QUEUED")
    SENDING = "SENDING", _("SENDING")
    SENT = "SENT", _("SENT")
    FAILED = "FAILED", _("FAILED")

class OutgoingEmail(models.Model):
    to = models.EmailField()
    cc = models.TextField(blank=True, default="")
    bcc = models.TextField(blank=True, default="")
    subject = models.CharField(max_length=255)
    text_body = models.TextField(blank=True, default="")
    html_body = models.TextField(blank=True, default="")
    attachments = models.JSONField(blank=True, default=list)
    status = models.CharField(max_length=16, choices=EmailStatus.choices, default=EmailStatus.QUEUED)
    error_message = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    priority = models.IntegerField(default=0)

    def __str__(self):
        return f"[{self.status}] {self.subject} -> {self.to}"
