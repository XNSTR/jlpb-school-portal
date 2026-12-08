from django.urls import path
from . import views

urlpatterns = [
    # JLPB Student Routes
    path('', views.jlpb_student_list, name='jlpb_student_list'),
    path('students/create/', views.jlpb_student_create, name='jlpb_student_create'),
    path('students/update/<int:jlpb_pk>/', views.jlpb_student_update, name='jlpb_student_update'),
    path('students/delete/<int:jlpb_pk>/', views.jlpb_student_delete, name='jlpb_student_delete'),

    # JLPB Teacher Routes
    path('teachers/', views.jlpb_teacher_list, name='jlpb_teacher_list'),
    path('teachers/create/', views.jlpb_teacher_create, name='jlpb_teacher_create'),
    path('teachers/update/<int:jlpb_pk>/', views.jlpb_teacher_update, name='jlpb_teacher_update'),
    path('teachers/delete/<int:jlpb_pk>/', views.jlpb_teacher_delete, name='jlpb_teacher_delete'),
]
