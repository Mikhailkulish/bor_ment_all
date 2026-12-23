from django.db import models


class MainPageContent(models.Model):
    title = models.CharField(
        'Заголовок',
        max_length=200,
        default='Современная медицинская диагностика',
    )
    subtitle = models.CharField(
        'Подзаголовок',
        max_length=300,
        blank=True,
    )
    description = models.TextField(
        'Описание компании',
        blank=True,
    )
    phone = models.CharField('Телефон', max_length=50, blank=True)
    email = models.EmailField('Email', blank=True)
    address = models.CharField('Адрес', max_length=255, blank=True)
    map_embed = models.TextField(
        'Карта (HTML iframe)',
        blank=True,
        help_text='Вставьте HTML-код iframe карты (Яндекс/Google).',
    )

    class Meta:
        verbose_name = 'Контент главной страницы'
        verbose_name_plural = 'Контент главной страницы'

    def __str__(self):
        return 'Контент главной страницы'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)


class ContactRequest(models.Model):
    name = models.CharField('Имя', max_length=200)
    phone = models.CharField('Телефон', max_length=50)
    email = models.EmailField('Email', blank=True)
    message = models.TextField('Сообщение')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    is_processed = models.BooleanField('Обработана', default=False)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заявка'
        verbose_name_plural = 'Заявки'

    def __str__(self):
        return f'{self.name} — {self.phone}'
