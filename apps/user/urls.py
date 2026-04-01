from django.urls import path
from .views import UserRegister,VerifyOTPView,ResendOTPView,LoginView
urlpatterns = [
    path('user/register/',UserRegister.as_view()),
    path('verify-otp/', VerifyOTPView.as_view()),
    path('resend-otp/', ResendOTPView.as_view()),
    path('login/', LoginView.as_view()),
]
