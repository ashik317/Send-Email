from django.contrib import admin
from .models import OutgoingEmail

@admin.register(OutgoingEmail)
class OutgoingEmailAdmin(admin.ModelAdmin):
    list_display = ("id", "to", "subject", "status", "created_at", "sent_at")
    list_filter = ("status", "created_at")
    search_fields = ("to", "subject", "error_message")
