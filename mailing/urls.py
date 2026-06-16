from django.urls import path

from mailing.views import (
    RecipientListView,
    RecipientCreateView,
    RecipientDetailView,
    RecipientUpdateView,
    RecipientDeleteView,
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
]