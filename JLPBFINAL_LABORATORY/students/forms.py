from django import forms
from .models import JLPBStudent, JLPBTeacher


def jlpb_validate_unique_identifier(
    jlpb_model,
    jlpb_field_name,
    jlpb_value,
    jlpb_instance_pk,
    jlpb_error_message,
):
    """Ensure an identifier value is unique across records, excluding the current instance."""
    jlpb_queryset = jlpb_model.objects.filter(**{jlpb_field_name: jlpb_value})
    if jlpb_instance_pk:
        jlpb_queryset = jlpb_queryset.exclude(pk=jlpb_instance_pk)
    if jlpb_queryset.exists():
        raise forms.ValidationError(jlpb_error_message)
    return jlpb_value


class JLPBStudentForm(forms.ModelForm):
    """Form for creating and updating JLPBStudent records."""

    class Meta:
        model = JLPBStudent
        fields = [
            'jlpb_student_id',
            'jlpb_first_name',
            'jlpb_last_name',
            'jlpb_email',
            'jlpb_course',
            'jlpb_year_level',
        ]

    def clean_jlpb_year_level(self):
        jlpb_year_level = self.cleaned_data['jlpb_year_level']
        if not 1 <= jlpb_year_level <= 4:
            raise forms.ValidationError(
                "Year level must be between 1 and 4."
            )
        return jlpb_year_level

    def clean_jlpb_student_id(self):
        return jlpb_validate_unique_identifier(
            jlpb_model=JLPBStudent,
            jlpb_field_name='jlpb_student_id',
            jlpb_value=self.cleaned_data['jlpb_student_id'],
            jlpb_instance_pk=self.instance.pk,
            jlpb_error_message="This student ID is already registered.",
        )


class JLPBTeacherForm(forms.ModelForm):
    """Form for creating and updating JLPBTeacher records."""

    class Meta:
        model = JLPBTeacher
        fields = [
            'jlpb_teacher_id',
            'jlpb_first_name',
            'jlpb_last_name',
            'jlpb_email',
            'jlpb_department',
            'jlpb_specialization',
        ]

    def clean_jlpb_teacher_id(self):
        return jlpb_validate_unique_identifier(
            jlpb_model=JLPBTeacher,
            jlpb_field_name='jlpb_teacher_id',
            jlpb_value=self.cleaned_data['jlpb_teacher_id'],
            jlpb_instance_pk=self.instance.pk,
            jlpb_error_message="This teacher ID is already registered.",
        )
