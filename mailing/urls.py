from django.urls import path
from django.contrib.auth import views as auth_views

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
    MessageDeleteView,

    MailingListView,
    MailingCreateView,
    MailingDetailView,
    MailingUpdateView,
    MailingDeleteView,

    toggle_mailing_activity,
    start_mailing,
)

app_name = "mailing"

urlpatterns = [

    path(
        "recipients/",
        RecipientListView.as_view(),
        name="recipient_list"
    ),

    path(
        "recipient/create/",
        RecipientCreateView.as_view(),
        name="recipient_create"
    ),

    path(
        "recipient/<int:pk>/",
        RecipientDetailView.as_view(),
        name="recipient_detail"
    ),

    path(
        "recipient/<int:pk>/update/",
        RecipientUpdateView.as_view(),
        name="recipient_update"
    ),

    path(
        "recipient/<int:pk>/delete/",
        RecipientDeleteView.as_view(),
        name="recipient_delete"
    ),

    path(
        "messages/",
        MessageListView.as_view(),
        name="message_list"
    ),

    path(
        "message/create/",
        MessageCreateView.as_view(),
        name="message_create"
    ),

    path(
        "message/<int:pk>/",
        MessageDetailView.as_view(),
        name="message_detail"
    ),

    path(
        "message/<int:pk>/update/",
        MessageUpdateView.as_view(),
        name="message_update"
    ),

    path(
        "message/<int:pk>/delete/",
        MessageDeleteView.as_view(),
        name="message_delete"
    ),

    path(
        "mailings/",
        MailingListView.as_view(),
        name="mailing_list"
    ),

    path(
        "mailing/create/",
        MailingCreateView.as_view(),
        name="mailing_create"
    ),

    path(
        "mailing/<int:pk>/",
        MailingDetailView.as_view(),
        name="mailing_detail"
    ),

    path(
        "mailing/<int:pk>/update/",
        MailingUpdateView.as_view(),
        name="mailing_update"
    ),

    path(
        "mailing/<int:pk>/delete/",
        MailingDeleteView.as_view(),
        name="mailing_delete"
    ),

    path(
        "mailing/<int:pk>/toggle/",
        toggle_mailing_activity,
        name="mailing_toggle"
    ),

    path(
        "mailing/<int:pk>/start/",
        start_mailing,
        name="mailing_start"
    ),

    path(
        'password_reset/',
        auth_views.PasswordResetView.as_view(
            template_name='users/password_reset_form.html'
        ),
        name='password_reset'
    ),

    path(
        'password_reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='users/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='users/password_reset_confirm.html'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='users/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
]