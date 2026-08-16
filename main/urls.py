from django.urls import path
from . import views

urlpatterns = [
    # Студенты (главная страница)
    path('', views.student_list, name='student_list'),
    path('student/<int:id>/', views.student_detail, name='student_detail'),
    path('student/add/', views.student_create, name='student_create'),
    path('student/<int:id>/edit/', views.student_update, name='student_update'),
    path('student/<int:id>/delete/', views.student_delete, name='student_delete'),

    # Группы
    path('groups/', views.group_list, name='group_list'),
    path('group/add/', views.group_create, name='group_create'),
    path('group/<int:id>/edit/', views.group_update, name='group_update'),
    path('group/<int:id>/delete/', views.group_delete, name='group_delete'),

    # Учителя
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teacher/add/', views.teacher_create, name='teacher_create'),
    path('teacher/<int:id>/edit/', views.teacher_update, name='teacher_update'),
    path('teacher/<int:id>/delete/', views.teacher_delete, name='teacher_delete'),
]