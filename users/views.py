from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from django.shortcuts import get_object_or_404, redirect

from users.forms import UserRegisterForm
from users.models import User
from users.services import is_manager


class RegisterView(CreateView):
    model = User
    form_class = UserRegisterForm
    template_name = 'users/register.html'
    success_url = reverse_lazy('login')


class UserListView(
    LoginRequiredMixin,
    ListView
):
    model = User

    def dispatch(self, request, *args, **kwargs):

        if not is_manager(request.user):
            return redirect('core:home')

        return super().dispatch(
            request,
            *args,
            **kwargs
        )


def toggle_user_activity(request, pk):

    if not is_manager(request.user):
        return redirect('core:home')

    user = get_object_or_404(
        User,
        pk=pk
    )

    if user != request.user:
        user.is_active = not user.is_active
        user.save()

    return redirect('users:user_list')