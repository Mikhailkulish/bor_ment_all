from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from appointments.models import Appointment
from catalog.models import Service
from doctors.models import Doctor

User = get_user_model()


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
class AppointmentsTests(TestCase):
    def setUp(self):
        self.patient = User.objects.create_user(
            email='patient@example.com',
            password='patientpass123',
        )
        self.admin = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
        )
        self.service = Service.objects.create(
            title='МРТ головного мозга',
            slug='mri-brain',
            short_description='Краткое описание',
            description='Подробное описание.',
            price='5000.00',
            is_active=True,
        )
        self.doctor = Doctor.objects.create(
            full_name='Иванов Иван Иванович',
            slug='ivanov-ivan',
            specialty='Кардиолог',
            bio='Биография врача.',
            experience_years=10,
            is_active=True,
        )

    def test_appointment_by_service_creates_record(self):
        self.client.force_login(self.patient)
        response = self.client.post(
            reverse('appointments:appointment_by_service', kwargs={'slug': self.service.slug}),
            {
                'date': '2030-01-01',
                'time': '10:00',
                'comment': 'Хочу на МРТ',
            },
        )
        self.assertEqual(response.status_code, 302)
        appointment = Appointment.objects.first()
        self.assertEqual(appointment.user, self.patient)
        self.assertEqual(appointment.service, self.service)
        self.assertIsNone(appointment.doctor)

    def test_appointment_by_doctor_creates_record(self):
        self.client.force_login(self.patient)
        response = self.client.post(
            reverse('appointments:appointment_by_doctor', kwargs={'slug': self.doctor.slug}),
            {
                'date': '2030-01-01',
                'time': '11:00',
                'comment': 'Консультация',
            },
        )
        self.assertEqual(response.status_code, 302)
        appointment = Appointment.objects.first()
        self.assertEqual(appointment.doctor, self.doctor)
        self.assertIsNone(appointment.service)

    def test_date_in_past_invalid(self):
        self.client.force_login(self.patient)
        response = self.client.post(
            reverse('appointments:appointment_by_service', kwargs={'slug': self.service.slug}),
            {
                'date': '2020-01-01',
                'time': '10:00',
                'comment': '',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'date', 'Дата не может быть в прошлом.')

    def test_appointment_list_only_own_records(self):
        Appointment.objects.create(
            user=self.patient,
            service=self.service,
            date='2030-01-01',
            time='10:00',
        )
        Appointment.objects.create(
            user=self.admin,
            doctor=self.doctor,
            date='2030-01-02',
            time='12:00',
        )
        self.client.force_login(self.patient)
        response = self.client.get(reverse('appointments:appointment_list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['appointments']), 1)
        self.assertEqual(response.context['appointments'][0].user, self.patient)

    def test_send_result_sends_email(self):
        appointment = Appointment.objects.create(
            user=self.patient,
            service=self.service,
            date='2030-01-01',
            time='10:00',
            result_text='Результат: всё в порядке.',
        )
        self.client.force_login(self.patient)
        response = self.client.post(
            reverse('appointments:send_result', kwargs={'pk': appointment.pk})
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Результат', mail.outbox[0].subject)
        self.assertIn('всё в порядке', mail.outbox[0].body)

    def test_send_result_without_result_shows_error(self):
        appointment = Appointment.objects.create(
            user=self.patient,
            service=self.service,
            date='2030-01-01',
            time='10:00',
        )
        self.client.force_login(self.patient)
        response = self.client.post(
            reverse('appointments:send_result', kwargs={'pk': appointment.pk}),
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Результат диагностики ещё не готов.')

    def test_patient_cannot_access_admin_list(self):
        self.client.force_login(self.patient)
        response = self.client.get(reverse('appointments:appointment_admin_list'))
        self.assertEqual(response.status_code, 403)

    def test_admin_can_access_all_appointments(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse('appointments:appointment_admin_list'))
        self.assertEqual(response.status_code, 200)
