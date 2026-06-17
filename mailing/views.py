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


class RecipientListView(
    LoginRequiredMixin,
    ListView
):
    model = Recipient

    def get_queryset(self):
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
