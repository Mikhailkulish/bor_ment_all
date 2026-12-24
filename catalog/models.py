from django.db import models
from django.urls import reverse


class Service(models.Model):
    title = models.CharField('Название услуги', max_length=200)
    slug = models.SlugField('Slug', unique=True)
    short_description = models.CharField(
        'Краткое описание',
        max_length=300,
        blank=True,
    )
    description = models.TextField('Подробное описание')
    price = models.DecimalField(
        'Цена',
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True,
    )
    image = models.ImageField(
        'Изображение',
        upload_to='services/',
        blank=True,
        null=True,
    )
    is_active = models.BooleanField('Активна', default=True)
    order = models.PositiveIntegerField('Порядок', default=0)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('catalog:service_detail', kwargs={'slug': self.slug})
