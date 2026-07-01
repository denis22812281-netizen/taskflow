from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.board, name='board'),
    path('project/<int:project_id>/', views.board, name='board_project'),
    path('project/<int:project_id>/task/new/', views.create_task, name='create_task'),
    path('task/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    path('task/<int:task_id>/status/', views.update_task_status, name='update_task_status'),
    path('project/new/', views.create_project, name='create_project'),
]
