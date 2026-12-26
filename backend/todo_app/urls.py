from django.urls import path
from . import views

urlpatterns = [
    path('tasks/', views.get_tasks, name='get-tasks'),
    path('tasks/create/', views.create_task, name='create-task'),
    
    path('tasks/<int:task_id>/update/', views.update_task, name='update-task'),
    path('tasks/<int:task_id>/delete/', views.delete_task, name='delete-task'),
    path('tasks/<int:task_id>/toggle/', views.toggle_complete, name='toggle-complete'),
]