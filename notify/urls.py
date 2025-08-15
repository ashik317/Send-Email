# notify/urls.py
from django.urls import path
from .views import whatsapp_verify, whatsapp_webhook

urlpatterns = [
    path("wa/verify/", whatsapp_verify),
    path("wa/webhook/", whatsapp_webhook),
]
