from django.conf import settings
from django.core.mail import send_mail
from django.utils import timezone

from mailing.models import Mailing, MailingAttempt


def send_mailing(mailing):
    """
    Отправляет письма всем получателям рассылки.
    Возвращает True при успешном запуске.
    """

    now = timezone.now()

    if now < mailing.start_time or now > mailing.end_time:
        raise ValueError(
            'Время отправки рассылки еще не наступило или уже прошло.'
        )

    if not mailing.is_enabled:
        raise ValueError(
            'Рассылка отключена менеджером.'
        )

    if not mailing.recipients.exists():
        raise ValueError(
            'У рассылки нет получателей.'
        )
    attempts = []

    for recipient in mailing.recipients.all():

        try:
            send_mail(
                subject=mailing.message.subject,
                message=mailing.message.body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[recipient.email],
                fail_silently=False,
            )

            attempts.append(
                MailingAttempt(
                    mailing=mailing,
                    status=MailingAttempt.SUCCESS,
                    server_response='Письмо успешно отправлено',
                )
            )

        except Exception as error:

            attempts.append(
                MailingAttempt(
                    mailing=mailing,
                    status=MailingAttempt.FAILED,
                    server_response=str(error),
                )
            )

    MailingAttempt.objects.bulk_create(attempts)

    return True