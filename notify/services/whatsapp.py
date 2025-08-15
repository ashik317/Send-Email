# notify/services/whatsapp.py
import requests
from django.conf import settings

BASE = "https://graph.facebook.com/v20.0"

def send_whatsapp_text(to_msisdn: str, text: str):
    url = f"{BASE}/{settings.WA_PHONE_NUMBER_ID}/messages"
    headers = {"Authorization": f"Bearer {settings.WA_TOKEN}"}
    data = {
        "messaging_product": "whatsapp",
        "to": to_msisdn,              # "8801XXXXXXXXX" with country code
        "type": "text",
        "text": {"body": text},
    }
    r = requests.post(url, json=data, headers=headers, timeout=20)
    r.raise_for_status()
    return r.json()
