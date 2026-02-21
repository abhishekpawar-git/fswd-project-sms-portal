from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('students/', views.student_list, name='student_list'),
    path('add/', views.student_add, name='student_add'),
    path('edit/<int:id>/', views.student_edit, name='student_edit'),
    path('delete/<int:id>/', views.student_delete, name='student_delete'),
    path('detail/<int:id>/', views.student_detail, name='student_detail'),
    path('ach/add/', views.achievement_add, name='achievement_add'),
    path('ach/status/<int:id>/<str:status>/', views.achievement_status),
]
