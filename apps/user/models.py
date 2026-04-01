from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class AccountUser(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    is_verified = models.BooleanField(default=False)

class OTPVerify(models.Model):
    otp=models.CharField(max_length=10)
    created_at=models.DateTimeField(auto_now_add=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE)

