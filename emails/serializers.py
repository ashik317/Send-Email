# emails/serializers.py
from rest_framework import serializers
from emails.models import OutgoingEmail

class OutgoingEmailSerializer(serializers.ModelSerializer):
    # Keep backward-compat alias: "body" writes to text_body
    body = serializers.CharField(source="text_body", required=False, allow_blank=True)

    # Show these in the form (comma-separated emails)
    cc = serializers.CharField(required=False, allow_blank=True)
    bcc = serializers.CharField(required=False, allow_blank=True)

    # If you store attachments as JSONField (list of dicts)
    attachments = serializers.JSONField(required=False)

    class Meta:
        model = OutgoingEmail
        fields = [
            "id",
            "to",
            "cc",
            "bcc",
            "subject",
            "body",
            "text_body",
            "html_body",
            "attachments",
            "status",
            "created_at",
            "sent_at",
            "error_message",
        ]
        read_only_fields = [
            "status",
            "created_at",
            "sent_at",
            "error_message"
        ]

    def validate(self, attrs):
        text = attrs.get("text_body") or (self.instance and self.instance.text_body)
        html = attrs.get("html_body") or (self.instance and self.instance.html_body)
        if not (text or html):
            raise serializers.ValidationError("Provide at least one of body/text_body or html_body.")
        return attrs
