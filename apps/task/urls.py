from django.urls import path
from .views import Taskview,StatusUpdated,TaskDeleteApi
urlpatterns = [
    path("task/",Taskview.as_view()),
    path("task/<int:id>/",Taskview.as_view()),
    path("update/status/",StatusUpdated.as_view()),
    path("task/delete/",TaskDeleteApi.as_view())
]
