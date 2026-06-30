from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView,
)

from mailing.forms import (
    RecipientForm,
    MessageForm,
    MailingForm,
)

from mailing.models import (
    Recipient,
    Message,
    Mailing,
    MailingAttempt,
)

from mailing.services import send_mailing
from users.services import is_manager
from django.core.cache import cache


class RecipientListView(
    LoginRequiredMixin,
    ListView
):
    model = Recipient

    def get_queryset(self):

        if is_manager(self.request.user):

            recipients = cache.get("all_recipients")

            if recipients is None:
                recipients = Recipient.objects.all()

                cache.set(
                    "all_recipients",
                    recipients,
                    60
                )

            return recipients

        recipients = cache.get(
            f"user_recipients_{self.request.user.pk}"
        )

        if recipients is None:

            recipients = Recipient.objects.filter(
                owner=self.request.user
            )

            cache.set(
                f"user_recipients_{self.request.user.pk}",
                recipients,
                60
            )

        return recipients

class RecipientDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = Recipient

    def get_queryset(self):

        if is_manager(self.request.user):
            return Recipient.objects.all()

        return Recipient.objects.filter(
            owner=self.request.user
        )


class RecipientCreateView(
    LoginRequiredMixin,
    CreateView
):
    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy(
        'mailing:recipient_list'
    )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class RecipientUpdateView(
    LoginRequiredMixin,
    UpdateView
):
    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy(
        'mailing:recipient_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Recipient.objects.all()

        return Recipient.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class RecipientDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model = Recipient

    success_url = reverse_lazy(
        'mailing:recipient_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Recipient.objects.all()

        return Recipient.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MessageListView(
    LoginRequiredMixin,
    ListView
):
    model = Message

    def get_queryset(self):

        if is_manager(self.request.user):

            messages = cache.get("all_messages")

            if messages is None:
                messages = Message.objects.all()

                cache.set(
                    "all_messages",
                    messages,
                    60
                )

            return messages

        messages = cache.get(
            f"user_messages_{self.request.user.pk}"
        )

        if messages is None:

            messages = Message.objects.filter(
                owner=self.request.user
            )

            cache.set(
                f"user_messages_{self.request.user.pk}",
                messages,
                60
            )

        return messages

class MessageDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = Message

    def get_queryset(self):

        if is_manager(self.request.user):
            return Message.objects.all()

        return Message.objects.filter(
            owner=self.request.user
        )


class MessageCreateView(
    LoginRequiredMixin,
    CreateView
):
    model = Message
    form_class = MessageForm

    success_url = reverse_lazy(
        'mailing:message_list'
    )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MessageUpdateView(
    LoginRequiredMixin,
    UpdateView
):
    model = Message
    form_class = MessageForm

    success_url = reverse_lazy(
        'mailing:message_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Message.objects.all()

        return Message.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MessageDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model = Message

    success_url = reverse_lazy(
        'mailing:message_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Message.objects.all()

        return Message.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MailingListView(
    LoginRequiredMixin,
    ListView
):
    model = Mailing

    def get_queryset(self):

        if is_manager(self.request.user):
            queryset = cache.get("all_mailings")

            if queryset is None:
                queryset = Mailing.objects.all()

                for mailing in queryset:
                    mailing.update_status()

                cache.set(
                    "all_mailings",
                    queryset,
                    60
                )

            return queryset

        queryset = cache.get(
            f"user_mailings_{self.request.user.pk}"
        )

        if queryset is None:

            queryset = Mailing.objects.filter(
                owner=self.request.user
            )

            for mailing in queryset:
                mailing.update_status()

            cache.set(
                f"user_mailings_{self.request.user.pk}",
                queryset,
                60
            )

        return queryset


class MailingDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = Mailing

    def get_queryset(self):

        if is_manager(self.request.user):
            return Mailing.objects.all()

        return Mailing.objects.filter(
            owner=self.request.user
        )

    def get_object(self, queryset=None):

        obj = super().get_object(queryset)

        obj.update_status()

        return obj


class MailingCreateView(
    LoginRequiredMixin,
    CreateView
):
    model = Mailing
    form_class = MailingForm

    success_url = reverse_lazy(
        'mailing:mailing_list'
    )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MailingUpdateView(
    LoginRequiredMixin,
    UpdateView
):
    model = Mailing
    form_class = MailingForm

    success_url = reverse_lazy(
        'mailing:mailing_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Mailing.objects.all()

        return Mailing.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response


class MailingDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model = Mailing

    success_url = reverse_lazy(
        'mailing:mailing_list'
    )

    def get_queryset(self):

        if is_manager(self.request.user):
            return Mailing.objects.all()

        return Mailing.objects.filter(
            owner=self.request.user
        )

    def form_valid(self, form):
        form.instance.owner = self.request.user

        response = super().form_valid(form)

        cache.clear()

        return response

class MailingAttemptListView(
    LoginRequiredMixin,
    ListView
):
    model = MailingAttempt

    def get_queryset(self):

        if is_manager(self.request.user):
            return MailingAttempt.objects.all()

        return MailingAttempt.objects.filter(
            mailing__owner=self.request.user
        )


class MailingAttemptDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = MailingAttempt

    def get_queryset(self):

        if is_manager(self.request.user):
            return MailingAttempt.objects.all()

        return MailingAttempt.objects.filter(
            mailing__owner=self.request.user
        )


def toggle_mailing_activity(request, pk):

    if not is_manager(request.user):
        return redirect('core:home')

    mailing = get_object_or_404(
        Mailing,
        pk=pk
    )

    mailing.is_enabled = not mailing.is_enabled
    mailing.save()

    return redirect('mailing:mailing_list')


def start_mailing(request, pk):

    mailing = get_object_or_404(
        Mailing,
        pk=pk
    )

    if mailing.owner != request.user and not is_manager(request.user):
        return redirect('mailing:mailing_list')

    try:

        send_mailing(mailing)

        messages.success(
            request,
            'Рассылка успешно отправлена.'
        )

    except Exception as error:

        messages.error(
            request,
            str(error)
        )

    return redirect('mailing:mailing_list')