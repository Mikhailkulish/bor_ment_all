from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from catalog.models import Service
from catalog.forms import ServiceForm

User = get_user_model()


class CatalogTests(TestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpass123',
        )
        self.patient = User.objects.create_user(
            email='patient@example.com',
            password='patientpass123',
        )
        self.service = Service.objects.create(
            title='МРТ головного мозга',
            slug='mri-brain',
            short_description='Краткое описание услуги',
            description='Подробное описание услуги МРТ.',
            price='5000.00',
            is_active=True,
        )

    def test_services_list_200(self):
        response = self.client.get(reverse('catalog:services_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'МРТ головного мозга')

    def test_service_detail_200(self):
        response = self.client.get(
            reverse('catalog:service_detail', kwargs={'slug': self.service.slug})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Подробное описание услуги МРТ.')

    def test_create_forbidden_for_patient(self):
        self.client.force_login(self.patient)
        response = self.client.get(reverse('catalog:service_create'))
        self.assertEqual(response.status_code, 403)

    def test_create_allowed_for_admin(self):
        self.client.force_login(self.admin)
        response = self.client.get(reverse('catalog:service_create'))
        self.assertEqual(response.status_code, 200)

    def test_admin_can_create_service(self):
        self.client.force_login(self.admin)
        response = self.client.post(reverse('catalog:service_create'), {
            'title': 'УЗИ брюшной полости',
            'slug': 'uzi-abdomen',
            'short_description': 'Краткое описание УЗИ',
            'description': 'Подробное описание УЗИ брюшной полости.',
            'price': '1500.00',
            'is_active': True,
            'order': 1,
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Service.objects.filter(slug='uzi-abdomen').exists())

    def test_admin_can_update_service(self):
        self.client.force_login(self.admin)
        response = self.client.post(
            reverse('catalog:service_update', kwargs={'slug': self.service.slug}),
            {
                'title': 'МРТ головного мозга (обновлено)',
                'slug': self.service.slug,
                'short_description': self.service.short_description,
                'description': self.service.description,
                'price': '5500.00',
                'is_active': True,
                'order': 0,
            },
        )
        self.assertEqual(response.status_code, 302)
        self.service.refresh_from_db()
        self.assertEqual(self.service.price, 5500)

    def test_admin_can_delete_service(self):
        self.client.force_login(self.admin)
        response = self.client.post(
            reverse('catalog:service_delete', kwargs={'slug': self.service.slug})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Service.objects.filter(slug=self.service.slug).exists())

    def test_form_validation(self):
        form = ServiceForm(data={
            'title': 'ab',
            'slug': 'bad slug!',
            'description': 'short',
            'price': '-10',
            'order': 0,
            'is_active': True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn('title', form.errors)
        self.assertIn('slug', form.errors)
        self.assertIn('description', form.errors)
        self.assertIn('price', form.errors)
