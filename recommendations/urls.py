
from django.urls import path
from . import views

urlpatterns = [
    path(
        'study-plan/',
        views.study_plan,
        name='study_plan'
    ),
    path(
        'study-plan/generate/',
        views.generate_plan,
        name='generate_plan'
    ),
    path(
        'study-plan/task/<int:task_id>/toggle/',
        views.toggle_task,
        name='toggle_task'
    ),
]
