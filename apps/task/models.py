from django.db import models
from apps.user.models import AccountUser
# Create your models here.
class Task(models.Model):
    user=models.ForeignKey(AccountUser,on_delete=models.CASCADE)
    title=models.CharField(max_length=150)
    description=models.TextField()
    STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('completed', 'Completed'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    due_date=models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)