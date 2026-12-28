from django.conf import settings
from django.db import models


class Appointment(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'Новая'
        CONFIRMED = 'confirmed', 'Подтверждена'
        DONE = 'done', 'Завершена'
        CANCELLED = 'cancelled', 'Отменена'
        RESULT_READY = 'result_ready', 'Результат готов'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='appointments',
        verbose_name='Пациент',
    )
    service = models.ForeignKey(
        'catalog.Service',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='appointments',
        verbose_name='Услуга',
    )
    doctor = models.ForeignKey(
        'doctors.Doctor',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='appointments',
        verbose_name='Врач',
    )
    date = models.DateField('Дата приёма')
    time = models.TimeField('Время приёма')
    comment = models.TextField('Комментарий', blank=True)
    status = models.CharField(
        'Статус',
        max_length=20,
        choices=Status.choices,
        default=Status.NEW,
    )

    # --- Результаты диагностики ---
    result_text = models.TextField('Текст результата', blank=True)
    result_file = models.FileField(
        'Файл результата',
        upload_to='results/',
        blank=True,
        null=True,
    )
    result_sent_at = models.DateTimeField(
        'Результат отправлен',
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField('Создана', auto_now_add=True)

    class Meta:
        ordering = ['-date', '-time']
        verbose_name = 'Запись на приём'
        verbose_name_plural = 'Записи на приём'

    def __str__(self):
        target = self.service or self.doctor
        return f'{self.user.email} — {target} — {self.date} {self.time}'

    def has_result(self):
        return bool(self.result_text or self.result_file)
