from django.test import TestCase
from django.urls import reverse


class MainPagesTests(TestCase):
    def test_main_page_200(self):
        response = self.client.get(reverse('main:main_page'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Современная медицинская диагностика')

    def test_about_page_200(self):
        response = self.client.get(reverse('main:about'))
        self.assertEqual(response.status_code, 200)

    def test_contacts_page_200(self):
        response = self.client.get(reverse('main:contacts'))
        self.assertEqual(response.status_code, 200)


class ContactFormTests(TestCase):
    def test_contact_form_valid_post_redirects(self):
        response = self.client.post(reverse('main:contacts'), {
            'name': 'Иван',
            'phone': '+79991234567',
            'email': 'ivan@example.com',
            'message': 'Хочу записаться на диагностику.',
        })
        self.assertEqual(response.status_code, 302)

    def test_contact_form_invalid_post_shows_errors(self):
        response = self.client.post(reverse('main:contacts'), {
            'name': 'И',
            'phone': '123',
            'message': 'коротко',
        })
        self.assertEqual(response.status_code, 200)
        self.assertFormError(response.context['form'], 'name', 'Имя должно содержать минимум 2 символа.')
        self.assertFormError(response.context['form'], 'phone', 'Введите корректный номер телефона (минимум 10 цифр).')
        self.assertFormError(response.context['form'], 'message', 'Сообщение должно содержать минимум 10 символов.')
