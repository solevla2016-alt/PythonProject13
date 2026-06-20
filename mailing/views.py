from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    DetailView,
    UpdateView,
    DeleteView,
)

from mailing.forms import RecipientForm
from mailing.models import Recipient
from django.contrib.auth.mixins import LoginRequiredMixin
from mailing.models import Recipient, Message
from mailing.forms import RecipientForm, MessageForm

from mailing.models import (
    Recipient,
    Message,
    Mailing,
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

from users.services import is_manager


class RecipientListView(
    LoginRequiredMixin,
    ListView
):
    model = Recipient

    def get_queryset(self):
        if is_manager(self.request.user):
            return Recipient.objects.all()

        return Recipient.objects.filter(
            owner=self.request.user
        )

class RecipientDetailView(
    LoginRequiredMixin,
    DetailView
):

    model = Recipient

    def get_queryset(self):
        return Recipient.objects.filter(
            owner=self.request.user
        )

class RecipientCreateView(
    LoginRequiredMixin,
    CreateView
):

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy('mailing:recipient_list')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)

class RecipientUpdateView(
    LoginRequiredMixin,
    UpdateView
):

    model = Recipient
    form_class = RecipientForm
    success_url = reverse_lazy('mailing:recipient_list')

    def get_queryset(self):
        return Recipient.objects.filter(
            owner=self.request.user
        )

class RecipientDeleteView(
    LoginRequiredMixin,
    DeleteView
):

    model = Recipient
    success_url = reverse_lazy('mailing:recipient_list')

    def get_queryset(self):
        return Recipient.objects.filter(
            owner=self.request.user
        )

class MessageListView(
    LoginRequiredMixin,
    ListView
):
    model = Message

    def get_queryset(self):
        if is_manager(self.request.user):
            return Message.objects.all()

        return Message.objects.filter(
            owner=self.request.user
        )

class MessageDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = Message

    def get_queryset(self):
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
        return super().form_valid(form)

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
        return Message.objects.filter(
            owner=self.request.user
        )

class MessageDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model = Message

    success_url = reverse_lazy(
        'mailing:message_list'
    )

    def get_queryset(self):
        return Message.objects.filter(
            owner=self.request.user
        )

class MailingListView(
    LoginRequiredMixin,
    ListView
):
    model = Mailing

    def get_queryset(self):
        if is_manager(self.request.user):
            return Mailing.objects.all()

        return Mailing.objects.filter(
            owner=self.request.user
        )

class MailingDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = Mailing

    def get_queryset(self):
        return Mailing.objects.filter(
            owner=self.request.user
        )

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
        return super().form_valid(form)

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
        return Mailing.objects.filter(
            owner=self.request.user
        )

class MailingDeleteView(
    LoginRequiredMixin,
    DeleteView
):
    model = Mailing

    success_url = reverse_lazy(
        'mailing:mailing_list'
    )

    def get_queryset(self):
        return Mailing.objects.filter(
            owner=self.request.user
        )

class MailingAttemptListView(
    LoginRequiredMixin,
    ListView
):
    model = MailingAttempt

    def get_queryset(self):
        return MailingAttempt.objects.filter(
            mailing__owner=self.request.user
        )

class MailingAttemptDetailView(
    LoginRequiredMixin,
    DetailView
):
    model = MailingAttempt

    def get_queryset(self):
        return MailingAttempt.objects.filter(
            mailing__owner=self.request.user
        )