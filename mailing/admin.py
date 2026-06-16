from django.contrib import admin

from mailing.models import (
    Recipient,
    Message,
    Mailing,
    MailingAttempt
)


@admin.register(Recipient)
class RecipientAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'full_name',
        'email',
        'owner',
    )

    search_fields = (
        'full_name',
        'email',
    )


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'subject',
        'owner',
    )


@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'status',
        'start_time',
        'end_time',
        'owner',
    )

    list_filter = (
        'status',
    )


@admin.register(MailingAttempt)
class MailingAttemptAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'status',
        'attempt_time',
        'mailing',
    )