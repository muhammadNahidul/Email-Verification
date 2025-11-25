from django.urls import path
from .views import RegisterView, LoginView, EmailVerifyView

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', LoginView.as_view()),
    path('verify/', EmailVerifyView.as_view()),
]
