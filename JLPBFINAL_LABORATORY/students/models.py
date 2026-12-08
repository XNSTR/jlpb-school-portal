from django.db import models


class JLPBStudent(models.Model):
    """Represents a student record in the JLPB school portal."""

    jlpb_student_id = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Student ID',
    )
    jlpb_first_name = models.CharField(
        max_length=100,
        verbose_name='First Name',
    )
    jlpb_last_name = models.CharField(
        max_length=100,
        verbose_name='Last Name',
    )
    jlpb_email = models.EmailField(verbose_name='Email')
    jlpb_course = models.CharField(
        max_length=100,
        verbose_name='Course',
    )
    jlpb_year_level = models.IntegerField(verbose_name='Year Level')

    class Meta:
        db_table = 'jlpb_students'
        ordering = ['jlpb_student_id']
        verbose_name = 'JLPB Student'
        verbose_name_plural = 'JLPB Students'

    def __str__(self):
        return f"{self.jlpb_student_id} - {self.jlpb_first_name} {self.jlpb_last_name}"


class JLPBTeacher(models.Model):
    """Represents a faculty/teacher record in the JLPB school portal."""

    jlpb_teacher_id = models.CharField(
        max_length=20,
        unique=True,
        verbose_name='Teacher ID',
    )
    jlpb_first_name = models.CharField(
        max_length=100,
        verbose_name='First Name',
    )
    jlpb_last_name = models.CharField(
        max_length=100,
        verbose_name='Last Name',
    )
    jlpb_email = models.EmailField(verbose_name='Email')
    jlpb_department = models.CharField(
        max_length=100,
        verbose_name='Department',
    )
    jlpb_specialization = models.CharField(
        max_length=100,
        verbose_name='Specialization',
    )

    class Meta:
        db_table = 'jlpb_teachers'
        ordering = ['jlpb_teacher_id']
        verbose_name = 'JLPB Teacher'
        verbose_name_plural = 'JLPB Teachers'

    def __str__(self):
        return f"{self.jlpb_teacher_id} - {self.jlpb_first_name} {self.jlpb_last_name}"
