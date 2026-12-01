from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_material, name='upload_material'),
    path('materials/', views.material_list, name='material_list'),
    path('materials/delete/<int:material_id>/', views.delete_material, name='delete_material'),

    path('subjects/create/', views.create_subject, name='create_subject'),
    path('topics/create/', views.create_topic, name='create_topic'),
    path('subjects/', views.subject_list, name='subject_list'),
    path(
    'subjects/edit/<int:subject_id>/',
    views.edit_subject,
    name='edit_subject'),
    path(
    'subjects/delete/<int:subject_id>/',
    views.delete_subject,
    name='delete_subject'),
    path(
    'topics/edit/<int:topic_id>/',
    views.edit_topic,
    name='edit_topic'),
    path(
    'topics/delete/<int:topic_id>/',
    views.delete_topic,
    name='delete_topic'),
    path('explore/', views.learner_subject_list, name='learner_subject_list'),

]