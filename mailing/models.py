from django.conf import settings
from django.db import models


class Recipient(models.Model):
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )

    full_name = models.CharField(
        max_length=255,
        verbose_name='ФИО'
    )

    comment = models.TextField(
        blank=True,
        verbose_name='Комментарий'
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Владелец'
    )

    def __str__(self):
        return f'{self.full_name} ({self.email})'

    class Meta:
        verbose_name = 'Получатель'
        verbose_name_plural = 'Получатели'

class Message(models.Model):
    subject = models.CharField(
        max_length=255,
        verbose_name='Тема письма'
    )

    body = models.TextField(
        verbose_name='Текст письма'
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Владелец'
    )

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'

class Mailing(models.Model):

    CREATED = 'created'
    STARTED = 'started'
    FINISHED = 'finished'

    STATUS_CHOICES = [
        (CREATED, 'Создана'),
        (STARTED, 'Запущена'),
        (FINISHED, 'Завершена'),
    ]

    start_time = models.DateTimeField(
        verbose_name='Дата начала'
    )

    end_time = models.DateTimeField(
        verbose_name='Дата окончания'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=CREATED,
        verbose_name='Статус'
    )

    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        verbose_name='Сообщение'
    )

    recipients = models.ManyToManyField(
        Recipient,
        verbose_name='Получатели'
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name='Владелец'
    )

    is_enabled = models.BooleanField(
        default=True,
        verbose_name='Активна'
    )

    def __str__(self):
        return f'Рассылка №{self.pk}'

    class Meta:
        verbose_name = 'Рассылка'
        verbose_name_plural = 'Рассылки'

class MailingAttempt(models.Model):

    SUCCESS = 'success'
    FAILED = 'failed'

    STATUS_CHOICES = [
        (SUCCESS, 'Успешно'),
        (FAILED, 'Не успешно'),
    ]

    attempt_time = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Дата попытки'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        verbose_name='Статус'
    )

    server_response = models.TextField(
        verbose_name='Ответ сервера'
    )

    mailing = models.ForeignKey(
        Mailing,
        on_delete=models.CASCADE,
        related_name='attempts',
        verbose_name='Рассылка'
    )

    def __str__(self):
        return f'{self.get_status_display()}'

    class Meta:
        verbose_name = 'Попытка рассылки'
        verbose_name_plural = 'Попытки рассылки'