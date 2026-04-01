from django.urls import path
from .views import Taskview
urlpatterns = [
    path("task/",Taskview.as_view())
]
