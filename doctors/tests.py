from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from doctors.models import Doctor

User = get_user_model()


class DoctorsTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
        )
        self.patient = User.objects.create_user(
            email='patient@example.com',
            password='patientpass123',
        )
        self.doctor = Doctor.objects.create(
            full_name='Иванов Иван Иванович',
            slug='ivanov-ivan',
            specialty='Кардиолог',
            bio='Опытный кардиолог.',
            experience_years=10,
            is_active=True,
        )

    def test_doctors_list_200(self):
        response = self.client.get(reverse('doctors:doctors_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Иванов Иван Иванович')

    def test_doctor_detail_200(self):
        response = self.client.get(
            reverse('doctors:doctor_detail', kwargs={'slug': self.doctor.slug})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Кардиолог')

    def test_create_forbidden_for_patient(self):
        self.client.force_login(self.patient)
        response = self.client.get(reverse('doctors:doctor_create'))
        self.assertEqual(response.status_code, 403)

    def test_admin_can_create_doctor(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('doctors:doctor_create'), {
            'full_name': 'Петров Пётр Петрович',
            'slug': 'petrov-petr',
            'specialty': 'Невролог',
            'bio': 'Опытный невролог.',
            'experience_years': 8,
            'is_active': True,
            'order': 1,
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Doctor.objects.filter(slug='petrov-petr').exists())

    def test_admin_can_delete_doctor(self):
        self.client.force_login(self.admin)
        response = self.client.post(
            reverse('doctors:doctor_delete', kwargs={'slug': self.doctor.slug})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Doctor.objects.filter(slug=self.doctor.slug).exists())
