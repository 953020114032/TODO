from celery import shared_task
from django.utils import timezone
from django.core.mail import send_mail
from datetime import timedelta
from .models import Task

@shared_task
def send_due_task_email():
    now = timezone.now()
    next_minute = now + timedelta(minutes=1)

    tasks = Task.objects.filter(
        due_date__gte=now,
        due_date__lt=next_minute,
        status='pending'
    )

    for task in tasks:

        due_local = timezone.localtime(task.due_date)

        subject = f"Reminder: Task Due Now - {task.title}"
        message = f"""
Hello,

This is a reminder that your task is due now.

Title: {task.title}
Description: {task.description}
Due Date: {due_local.strftime("%Y-%m-%d %H:%M:%S")}

Please complete it before the deadline.
"""

        send_mail(
            subject,
            message,
            'your_email@gmail.com',
            [task.user.user.email],
            fail_silently=False,
        )

    return "Reminder emails sent"