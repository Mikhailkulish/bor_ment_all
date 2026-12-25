from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

User = get_user_model()


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
class UsersTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
        )
        self.patient = User.objects.create_user(
            email='patient@example.com',
            password='patientpass123',
        )

    def test_register_creates_user_and_sends_email(self):
        response = self.client.post(reverse('users:register'), {
            'email': 'new@example.com',
            'password1': 'StrongPass123!',
            'password2': 'StrongPass123!',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(email='new@example.com').exists())
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Bor Ment All', mail.outbox[0].subject)
        self.assertIn('http://testserver/', mail.outbox[0].body)

    def test_login_redirects_to_profile(self):
        response = self.client.post(reverse('users:login'), {
            'username': 'patient@example.com',
            'password': 'patientpass123',
        })
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(response, reverse('users:profile'))

    def test_profile_requires_login(self):
        response = self.client.get(reverse('users:profile'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('users:login'), response.url)

    def test_profile_update(self):
        self.client.force_login(self.patient)
        response = self.client.post(reverse('users:profile'), {
            'email': 'patient@example.com',
            'phone_number': '+79990000000',
            'country': 'Россия',
        })
        self.assertEqual(response.status_code, 302)
        self.patient.refresh_from_db()
        self.assertEqual(self.patient.phone_number, '+79990000000')

    def test_logout_only_post(self):
        self.client.force_login(self.patient)
        response_get = self.client.get(reverse('users:logout'))
        self.assertEqual(response_get.status_code, 405)
        response_post = self.client.post(reverse('users:logout'))
        self.assertEqual(response_post.status_code, 302)
