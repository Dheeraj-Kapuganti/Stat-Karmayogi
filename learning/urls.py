from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_material, name='upload_material'),
    path('materials/', views.material_list, name='material_list'),
    path('materials/delete/<int:material_id>/', views.delete_material, name='delete_material'),
]