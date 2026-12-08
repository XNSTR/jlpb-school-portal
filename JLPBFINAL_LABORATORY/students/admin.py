from django.contrib import admin
from .models import JLPBStudent, JLPBTeacher


@admin.register(JLPBStudent)
class JLPBStudentAdmin(admin.ModelAdmin):
    list_display = (
        'jlpb_student_id',
        'jlpb_first_name',
        'jlpb_last_name',
        'jlpb_email',
        'jlpb_course',
        'jlpb_year_level',
    )
    search_fields = ('jlpb_student_id', 'jlpb_first_name', 'jlpb_last_name', 'jlpb_course')


@admin.register(JLPBTeacher)
class JLPBTeacherAdmin(admin.ModelAdmin):
    list_display = (
        'jlpb_teacher_id',
        'jlpb_first_name',
        'jlpb_last_name',
        'jlpb_email',
        'jlpb_department',
        'jlpb_specialization',
    )
    search_fields = ('jlpb_teacher_id', 'jlpb_first_name', 'jlpb_last_name', 'jlpb_department')
