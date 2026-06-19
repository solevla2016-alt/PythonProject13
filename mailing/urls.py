from django.urls import path

from mailing.views import (
    RecipientListView,
    RecipientCreateView,
    RecipientDetailView,
    RecipientUpdateView,
    RecipientDeleteView,

    MessageListView,
    MessageCreateView,
    MessageDetailView,
    MessageUpdateView,
    MessageDeleteView, MailingListView, MailingCreateView, MailingDetailView, MailingUpdateView, MailingDeleteView,
)

app_name = 'mailing'

urlpatterns = [
    path(
        'recipients/',
        RecipientListView.as_view(),
        name='recipient_list'
    ),

    path(
        'recipient/create/',
        RecipientCreateView.as_view(),
        name='recipient_create'
    ),

    path(
        'recipient/<int:pk>/',
        RecipientDetailView.as_view(),
        name='recipient_detail'
    ),

    path(
        'recipient/<int:pk>/update/',
        RecipientUpdateView.as_view(),
        name='recipient_update'
    ),

    path(
        'recipient/<int:pk>/delete/',
        RecipientDeleteView.as_view(),
        name='recipient_delete'
    ),

    path(
        'messages/',
        MessageListView.as_view(),
        name='message_list'
    ),

    path(
        'message/create/',
        MessageCreateView.as_view(),
        name='message_create'
    ),

    path(
        'message/<int:pk>/',
        MessageDetailView.as_view(),
        name='message_detail'
    ),

    path(
        'message/<int:pk>/update/',
        MessageUpdateView.as_view(),
        name='message_update'
    ),

    path(
        'message/<int:pk>/delete/',
        MessageDeleteView.as_view(),
        name='message_delete'
    ),

    path(
        'mailings/',
        MailingListView.as_view(),
        name='mailing_list'
    ),

    path(
        'mailing/create/',
        MailingCreateView.as_view(),
        name='mailing_create'
    ),

    path(
        'mailing/<int:pk>/',
        MailingDetailView.as_view(),
        name='mailing_detail'
    ),

    path(
        'mailing/<int:pk>/update/',
        MailingUpdateView.as_view(),
        name='mailing_update'
    ),

    path(
        'mailing/<int:pk>/delete/',
        MailingDeleteView.as_view(),
        name='mailing_delete'
    ),

    #path(
        #'attempts/',
        #MailingAttemptListView.as_view(),
        #name='attempt_list'
    #),

    #path(
        #'attempt/<int:pk>/',
        #MailingAttemptDetailView.as_view(),
        #name='attempt_detail'
    #),
]