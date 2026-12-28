from django.db import models
from django.urls import reverse


class Doctor(models.Model):
    full_name = models.CharField('ФИО', max_length=200)
    slug = models.SlugField('Slug', unique=True)
    specialty = models.CharField('Специальность', max_length=200)
    photo = models.ImageField(
        'Фото',
        upload_to='doctors/',
        blank=True,
        null=True,
    )
    bio = models.TextField('Биография', blank=True)
    experience_years = models.PositiveIntegerField('Стаж (лет)', default=0)
    is_active = models.BooleanField('Активен', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        ordering = ['order', 'full_name']
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse('doctors:doctor_detail', kwargs={'slug': self.slug})
