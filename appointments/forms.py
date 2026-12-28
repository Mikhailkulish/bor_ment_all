from django import forms
from django.utils import timezone

from .models import Appointment


class BaseAppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['date', 'time', 'comment']
        widgets = {
            'date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date',
            }),
            'time': forms.TimeInput(attrs={
                'class': 'form-control',
                'type': 'time',
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Комментарий (необязательно)',
            }),
        }

    def clean_date(self):
        date = self.cleaned_data['date']
        if date < timezone.localdate():
            raise forms.ValidationError('Дата не может быть в прошлом.')
        return date


class ServiceAppointmentForm(BaseAppointmentForm):
    """Запись на приём по выбранной услуге."""


class DoctorAppointmentForm(BaseAppointmentForm):
    """Запись на приём к выбранному врачу."""


class AppointmentAdminForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'user', 'service', 'doctor', 'date', 'time',
            'comment', 'status', 'result_text', 'result_file',
        ]
        widgets = {
            'user': forms.Select(attrs={'class': 'form-control'}),
            'service': forms.Select(attrs={'class': 'form-control'}),
            'doctor': forms.Select(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'result_text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'result_file': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }
