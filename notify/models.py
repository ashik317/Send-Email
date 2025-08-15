# notify/models.py
from django.db import models
from django.utils.translation import gettext_lazy as _

class Channel(models.TextChoices):
    EMAIL = "EMAIL", _("Email")
    WHATSAPP = "WHATSAPP", _("WhatsApp")
    SMS = "SMS", _("SMS")
    PUSH = "PUSH", _("Push")
    INAPP = "INAPP", _("In-App")

class Conversation(models.Model):
    channel = models.CharField(max_length=16, choices=Channel.choices)
    user_id = models.CharField(max_length=128, blank=True, default="")  # your app's user
    external_id = models.CharField(max_length=128, blank=True, default="")  # e.g., WhatsApp phone number
    created_at = models.DateTimeField(auto_now_add=True)

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    direction = models.CharField(max_length=8, choices=[("IN","IN"),("OUT","OUT")])
    text = models.TextField(blank=True, default="")
    payload = models.JSONField(blank=True, default=dict)    # full provider payload
    created_at = models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
    channel = models.CharField(max_length=16, choices=Channel.choices)
    to = models.CharField(max_length=255)                   # email / phone / fcm token
    subject = models.CharField(max_length=255, blank=True, default="")
    text = models.TextField(blank=True, default="")
    html = models.TextField(blank=True, default="")
    meta = models.JSONField(blank=True, default=dict)       # template params, etc.
    status = models.CharField(max_length=16, default="QUEUED")  # QUEUED/SENT/FAILED
    error = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
