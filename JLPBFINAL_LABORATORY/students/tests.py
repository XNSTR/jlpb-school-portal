from django.test import TestCase
from django.urls import reverse

from .models import JLPBStudent, JLPBTeacher


class JLPBStudentCrudTests(TestCase):
    def test_jlpb_student_crud_flow(self):
        # Create
        jlpb_create_resp = self.client.post(
            reverse('jlpb_student_create'),
            {
                'jlpb_student_id': 'JLPB-2026-001',
                'jlpb_first_name': 'Juan',
                'jlpb_last_name': 'Dela Cruz',
                'jlpb_email': 'juan@example.com',
                'jlpb_course': 'BSIT',
                'jlpb_year_level': 3,
            },
        )
        self.assertRedirects(jlpb_create_resp, reverse('jlpb_student_list'))
        jlpb_student = JLPBStudent.objects.get(jlpb_student_id='JLPB-2026-001')

        # List
        jlpb_list_resp = self.client.get(reverse('jlpb_student_list'))
        self.assertEqual(jlpb_list_resp.status_code, 200)
        self.assertContains(jlpb_list_resp, 'Juan Dela Cruz')

        # Update
        jlpb_update_resp = self.client.post(
            reverse('jlpb_student_update', args=[jlpb_student.pk]),
            {
                'jlpb_student_id': 'JLPB-2026-001',
                'jlpb_first_name': 'Juan',
                'jlpb_last_name': 'Santos',
                'jlpb_email': 'juan@example.com',
                'jlpb_course': 'BSCS',
                'jlpb_year_level': 4,
            },
        )
        self.assertRedirects(jlpb_update_resp, reverse('jlpb_student_list'))
        jlpb_student.refresh_from_db()
        self.assertEqual(jlpb_student.jlpb_last_name, 'Santos')
        self.assertEqual(jlpb_student.jlpb_course, 'BSCS')

        # Delete
        jlpb_delete_resp = self.client.post(
            reverse('jlpb_student_delete', args=[jlpb_student.pk])
        )
        self.assertRedirects(jlpb_delete_resp, reverse('jlpb_student_list'))
        self.assertFalse(JLPBStudent.objects.filter(pk=jlpb_student.pk).exists())

    def test_jlpb_student_year_level_validation(self):
        jlpb_resp = self.client.post(
            reverse('jlpb_student_create'),
            {
                'jlpb_student_id': 'JLPB-2026-002',
                'jlpb_first_name': 'Maria',
                'jlpb_last_name': 'Clara',
                'jlpb_email': 'maria@example.com',
                'jlpb_course': 'BSIT',
                'jlpb_year_level': 5,
            },
        )
        self.assertEqual(jlpb_resp.status_code, 200)
        self.assertFalse(JLPBStudent.objects.filter(jlpb_student_id='JLPB-2026-002').exists())


class JLPBTeacherCrudTests(TestCase):
    def test_jlpb_teacher_crud_flow(self):
        # Create
        jlpb_create_resp = self.client.post(
            reverse('jlpb_teacher_create'),
            {
                'jlpb_teacher_id': 'JLPB-FAC-001',
                'jlpb_first_name': 'Ana',
                'jlpb_last_name': 'Reyes',
                'jlpb_email': 'ana@example.com',
                'jlpb_department': 'CCS',
                'jlpb_specialization': 'Web Development',
            },
        )
        self.assertRedirects(jlpb_create_resp, reverse('jlpb_teacher_list'))
        jlpb_teacher = JLPBTeacher.objects.get(jlpb_teacher_id='JLPB-FAC-001')

        # List
        jlpb_list_resp = self.client.get(reverse('jlpb_teacher_list'))
        self.assertEqual(jlpb_list_resp.status_code, 200)
        self.assertContains(jlpb_list_resp, 'Ana Reyes')

        # Update
        jlpb_update_resp = self.client.post(
            reverse('jlpb_teacher_update', args=[jlpb_teacher.pk]),
            {
                'jlpb_teacher_id': 'JLPB-FAC-001',
                'jlpb_first_name': 'Ana',
                'jlpb_last_name': 'Reyes',
                'jlpb_email': 'ana@example.com',
                'jlpb_department': 'CCS',
                'jlpb_specialization': 'Database Systems',
            },
        )
        self.assertRedirects(jlpb_update_resp, reverse('jlpb_teacher_list'))
        jlpb_teacher.refresh_from_db()
        self.assertEqual(jlpb_teacher.jlpb_specialization, 'Database Systems')

        # Delete
        jlpb_delete_resp = self.client.post(
            reverse('jlpb_teacher_delete', args=[jlpb_teacher.pk])
        )
        self.assertRedirects(jlpb_delete_resp, reverse('jlpb_teacher_list'))
        self.assertFalse(JLPBTeacher.objects.filter(pk=jlpb_teacher.pk).exists())
