from django.urls import path, include, reverse_lazy
from . import views
from django.contrib.auth.views import LogoutView, LoginView, PasswordResetDoneView, PasswordResetConfirmView, \
    PasswordResetCompleteView

from .views import RegisterView
from .forms import UserLoginForm

app_name = 'project_users'

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(template_name='project_users/login.html', form_class=UserLoginForm,
                                     redirect_authenticated_user=True), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('reset-password/', views.ResetPasswordView.as_view(), name='password_reset'),
    path('reset-password/done/', PasswordResetDoneView.as_view(template_name='project_users/password_reset_done.html'),
         name='password_reset_done'),
    path('reset-password/confirm/<uidb64>/<token>/',
         PasswordResetConfirmView.as_view(template_name='project_users/password_reset_confirm.html',
                                          success_url=reverse_lazy('project_users:password_reset_complete')),
         name='password_reset_confirm'),
    path('reset-password/complete/',
         PasswordResetCompleteView.as_view(template_name='project_users/password_reset_complete.html'),
         name='password_reset_complete'),
]
