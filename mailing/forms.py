from django import forms
from django.utils import timezone

from mailing.models import (
    Recipient,
    Message,
    Mailing,
)


class RecipientForm(forms.ModelForm):

    class Meta:
        model = Recipient

        fields = (
            'email',
            'full_name',
            'comment',
        )


class MessageForm(forms.ModelForm):

    class Meta:
        model = Message

        fields = (
            'subject',
            'body',
        )


class MailingForm(forms.ModelForm):

    class Meta:
        model = Mailing

        fields = (
            'start_time',
            'end_time',
            'status',
            'message',
            'recipients',
            'is_enabled',
        )

        widgets = {

            'start_time': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control'
                }
            ),

            'end_time': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control'
                }
            ),

            'status': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'message': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            'recipients': forms.SelectMultiple(
                attrs={
                    'class': 'form-select'
                }
            ),

            'is_enabled': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
        }

    def clean(self):

        cleaned_data = super().clean()

        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and end_time:

            if start_time >= end_time:
                raise forms.ValidationError(
                    'Дата начала должна быть раньше даты окончания.'
                )

        if start_time:

            if start_time < timezone.now():
                raise forms.ValidationError(
                    'Дата начала рассылки не может быть в прошлом.'
                )

        return cleaned_data