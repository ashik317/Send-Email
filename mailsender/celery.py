import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mailsender.settings")  # ← your project settings module

app = Celery("mailsender")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
