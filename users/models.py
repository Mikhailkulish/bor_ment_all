from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        PATIENT = 'patient', 'Пациент'
        DOCTOR = 'doctor', 'Врач'
        ADMIN = 'admin', 'Администратор'

    username = None
    email = models.EmailField(unique=True, verbose_name='Email')
    role = models.CharField('Роль', max_length=20, choices=Role.choices, default=Role.PATIENT)
    avatar = models.ImageField(
        upload_to='users/avatars/', verbose_name='Аватар',
        help_text='Ваш аватар', blank=True, null=True,
    )
    phone_number = models.CharField(
        max_length=35, verbose_name='Телефон',
        help_text='Ваш номер телефона', blank=True, default='',
    )
    country = models.CharField(
        max_length=35, verbose_name='Страна',
        help_text='Ваша страна', blank=True, default='',
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.email
