# mailer/views.py
from django.db import transaction
from django.utils import timezone  # keep if you show sent_at somewhere else
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateAPIView
from rest_framework.response import Response
from rest_framework import status as http_status

from .models import OutgoingEmail, EmailStatus
from .serializers import OutgoingEmailSerializer
from .tasks import send_email_task  # Celery task (does the actual sending)


class EmailListCreateView(ListCreateAPIView):

    serializer_class = OutgoingEmailSerializer
    queryset = OutgoingEmail.objects.all().order_by("-created_at")

    def perform_create(self, serializer):
        # 1) Save as QUEUED
        email: OutgoingEmail = serializer.save(status=EmailStatus.QUEUED)

        # 2) Enqueue Celery task AFTER transaction commits (prevents race conditions)
        transaction.on_commit(lambda: send_email_task.delay(email.id))


class EmailDetailView(RetrieveUpdateAPIView):

    serializer_class = OutgoingEmailSerializer
    queryset = OutgoingEmail.objects.all()

    def patch(self, request, *args, **kwargs):
        action = request.query_params.get("action")
        instance: OutgoingEmail = self.get_object()

        if action == "retry":
            if instance.status not in (EmailStatus.FAILED, EmailStatus.QUEUED):
                return Response(
                    {"detail": f"Only FAILED/QUEUED emails can be retried (current: {instance.status})."},
                    status=http_status.BAD_REQUEST,
                )

            # Set back to QUEUED and re-enqueue
            instance.status = EmailStatus.QUEUED
            instance.error_message = ""
            instance.save(update_fields=["status", "error_message"])

            transaction.on_commit(lambda: send_email_task.delay(instance.id))
            return Response({"detail": "Email re-queued for sending."}, status=http_status.OK)

        # Default behavior (field updates via serializer)
        return super().patch(request, *args, **kwargs)
