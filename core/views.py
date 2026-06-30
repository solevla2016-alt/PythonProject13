from django.shortcuts import render
from django.core.cache import cache

from mailing.models import (
    Mailing,
    Recipient,
    MailingAttempt,
)


def home(request):

    context = cache.get("home_page")

    if context is None:

        total_mailings = Mailing.objects.count()

        active_mailings = Mailing.objects.filter(
            status=Mailing.STARTED
        ).count()

        recipients_count = Recipient.objects.count()

        success_attempts = MailingAttempt.objects.filter(
            status=MailingAttempt.SUCCESS
        ).count()

        failed_attempts = MailingAttempt.objects.filter(
            status=MailingAttempt.FAILED
        ).count()

        latest_mailings = Mailing.objects.order_by(
            "-id"
        )[:5]

        context = {
            "total_mailings": total_mailings,
            "active_mailings": active_mailings,
            "recipients_count": recipients_count,
            "success_attempts": success_attempts,
            "failed_attempts": failed_attempts,
            "latest_mailings": latest_mailings,
        }

        cache.set(
            "home_page",
            context,
            60
        )   # кэш на 60 секунд

    return render(
        request,
        "core/home.html",
        context,
    )