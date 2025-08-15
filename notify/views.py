# notify/views.py
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .models import Conversation, Message, Channel

def whatsapp_verify(request):
    if request.method == "GET":
        mode = request.GET.get("hub.mode")
        token = request.GET.get("hub.verify_token")
        challenge = request.GET.get("hub.challenge")
        if mode == "subscribe" and token == settings.WA_VERIFY_TOKEN:
            return HttpResponse(challenge)
    return HttpResponse(status=403)

@csrf_exempt
def whatsapp_webhook(request):
    # Meta posts inbound messages here
    payload = request.body
    try:
        data = json.loads(payload)
        for entry in data.get("entry", []):
            for change in entry.get("changes", []):
                value = change.get("value", {})
                msgs = value.get("messages", [])
                for m in msgs:
                    frm = m.get("from")
                    text = m.get("text", {}).get("body", "")
                    conv, _ = Conversation.objects.get_or_create(
                        channel=Channel.WHATSAPP, external_id=frm
                    )
                    Message.objects.create(
                        conversation=conv, direction="IN", text=text, payload=m
                    )
                    # TODO: call your bot/LLM here and enqueue reply via Celery
    except Exception:
        pass
    return HttpResponse(status=200)
