import base64
from django.core.mail import EmailMultiAlternatives
from django.conf import settings

def send_email_now(subject, text_body, html_body, to, cc=None, bcc=None, attachments=None):
    msg = EmailMultiAlternatives(
        subject=subject,
        body=text_body or "",
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[to] if isinstance(to, str) else list(to),
        cc=[e.strip() for e in (cc or "").split(",") if e.strip()],
        bcc=[e.strip() for e in (bcc or "").split(",") if e.strip()],
    )
    if html_body:
        msg.attach_alternative(html_body, "text/html")
    for att in attachments or []:
        name = att.get("name", "file")
        mimetype = att.get("mimetype", "application/octet-stream")
        content_b64 = att.get("content", "")
        if content_b64:
            msg.attach(name, base64.b64decode(content_b64), mimetype)
    return msg.send(fail_silently=False)
