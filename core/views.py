from django.shortcuts import render

from mailing.models import Mailing, Recipient, MailingAttempt


def home(request):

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


    context = {
        'total_mailings': total_mailings,
        'active_mailings': active_mailings,
        'recipients_count': recipients_count,
        'success_attempts': success_attempts,
        'failed_attempts': failed_attempts,
    }

    return render(
        request,
        'core/home.html',
        context
    )