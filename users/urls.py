from django.urls import path
from django.contrib.auth import views as auth_views

from users.views import (
    RegisterView,
    UserListView,
    toggle_user_activity,
)

app_name = 'users'

urlpatterns = [

    path(
        'register/',
        RegisterView.as_view(),
        name='register'
    ),

    path(
        '',
        UserListView.as_view(),
        name='user_list'
    ),

    path(
        'toggle/<int:pk>/',
        toggle_user_activity,
        name='toggle_user'
    ),
]