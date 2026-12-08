from django.shortcuts import get_object_or_404, redirect, render

from .forms import JLPBStudentForm, JLPBTeacherForm
from .models import JLPBStudent, JLPBTeacher


def _jlpb_handle_form_submission(
    jlpb_request,
    jlpb_form_class,
    jlpb_template_name,
    jlpb_redirect_name,
    jlpb_page_title,
    jlpb_instance=None,
):
    """Shared handler for create and update form views."""
    if jlpb_request.method == 'POST':
        jlpb_form = jlpb_form_class(jlpb_request.POST, instance=jlpb_instance)
        if jlpb_form.is_valid():
            jlpb_form.save()
            return redirect(jlpb_redirect_name)
    else:
        jlpb_form = jlpb_form_class(instance=jlpb_instance)

    jlpb_context = {
        'jlpb_form': jlpb_form,
        'jlpb_title': jlpb_page_title,
    }
    return render(jlpb_request, jlpb_template_name, jlpb_context)


def _jlpb_handle_record_deletion(
    jlpb_request,
    jlpb_model_class,
    jlpb_pk,
    jlpb_template_name,
    jlpb_redirect_name,
    jlpb_context_key,
):
    """Shared handler for delete confirmation and execution."""
    jlpb_record = get_object_or_404(jlpb_model_class, pk=jlpb_pk)
    if jlpb_request.method == 'POST':
        jlpb_record.delete()
        return redirect(jlpb_redirect_name)
    return render(jlpb_request, jlpb_template_name, {jlpb_context_key: jlpb_record})


# ==================== JLPB STUDENT VIEWS ====================

def jlpb_student_list(jlpb_request):
    """Display all JLPB student records ordered by student ID."""
    jlpb_students = JLPBStudent.objects.all()
    return render(
        jlpb_request,
        'students/student_list.html',
        {'jlpb_students': jlpb_students},
    )


def jlpb_student_create(jlpb_request):
    """Create a new JLPB student record."""
    return _jlpb_handle_form_submission(
        jlpb_request=jlpb_request,
        jlpb_form_class=JLPBStudentForm,
        jlpb_template_name='students/student_form.html',
        jlpb_redirect_name='jlpb_student_list',
        jlpb_page_title='Add Student',
    )


def jlpb_student_update(jlpb_request, jlpb_pk):
    """Update an existing JLPB student record."""
    jlpb_student = get_object_or_404(JLPBStudent, pk=jlpb_pk)
    return _jlpb_handle_form_submission(
        jlpb_request=jlpb_request,
        jlpb_form_class=JLPBStudentForm,
        jlpb_template_name='students/student_form.html',
        jlpb_redirect_name='jlpb_student_list',
        jlpb_page_title='Update Student',
        jlpb_instance=jlpb_student,
    )


def jlpb_student_delete(jlpb_request, jlpb_pk):
    """Delete a JLPB student record after confirmation."""
    return _jlpb_handle_record_deletion(
        jlpb_request=jlpb_request,
        jlpb_model_class=JLPBStudent,
        jlpb_pk=jlpb_pk,
        jlpb_template_name='students/student_confirm_delete.html',
        jlpb_redirect_name='jlpb_student_list',
        jlpb_context_key='jlpb_student',
    )


# ==================== JLPB TEACHER VIEWS ====================

def jlpb_teacher_list(jlpb_request):
    """Display all JLPB teacher records ordered by teacher ID."""
    jlpb_teachers = JLPBTeacher.objects.all()
    return render(
        jlpb_request,
        'students/teacher_list.html',
        {'jlpb_teachers': jlpb_teachers},
    )


def jlpb_teacher_create(jlpb_request):
    """Create a new JLPB teacher record."""
    return _jlpb_handle_form_submission(
        jlpb_request=jlpb_request,
        jlpb_form_class=JLPBTeacherForm,
        jlpb_template_name='students/teacher_form.html',
        jlpb_redirect_name='jlpb_teacher_list',
        jlpb_page_title='Add Teacher',
    )


def jlpb_teacher_update(jlpb_request, jlpb_pk):
    """Update an existing JLPB teacher record."""
    jlpb_teacher = get_object_or_404(JLPBTeacher, pk=jlpb_pk)
    return _jlpb_handle_form_submission(
        jlpb_request=jlpb_request,
        jlpb_form_class=JLPBTeacherForm,
        jlpb_template_name='students/teacher_form.html',
        jlpb_redirect_name='jlpb_teacher_list',
        jlpb_page_title='Update Teacher',
        jlpb_instance=jlpb_teacher,
    )


def jlpb_teacher_delete(jlpb_request, jlpb_pk):
    """Delete a JLPB teacher record after confirmation."""
    return _jlpb_handle_record_deletion(
        jlpb_request=jlpb_request,
        jlpb_model_class=JLPBTeacher,
        jlpb_pk=jlpb_pk,
        jlpb_template_name='students/teacher_confirm_delete.html',
        jlpb_redirect_name='jlpb_teacher_list',
        jlpb_context_key='jlpb_teacher',
    )
