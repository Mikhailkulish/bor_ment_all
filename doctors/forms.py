import re

from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            'full_name',
            'slug',
            'specialty',
            'photo',
            'bio',
            'experience_years',
            'is_active',
            'order',
        ]
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Иванов Иван Иванович',
            }),
            'slug': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'ivanov-ivan',
            }),
            'specialty': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Врач-кардиолог',
            }),
            'photo': forms.ClearableFileInput(attrs={
                'class': 'form-control',
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Образование, опыт, специализация',
            }),
            'experience_years': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '10',
            }),
            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input',
            }),
            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0',
            }),
        }
        labels = {
            'full_name': 'ФИО',
            'slug': 'Slug (латиницей)',
            'specialty': 'Специальность',
            'photo': 'Фото',
            'bio': 'Биография',
            'experience_years': 'Стаж (лет)',
            'is_active': 'Активен',
            'order': 'Порядок',
        }
        help_texts = {
            'slug': 'Используется в URL. Например: ivanov-ivan',
        }

    def clean_full_name(self):
        full_name = self.cleaned_data['full_name'].strip()
        if len(full_name) < 5:
            raise forms.ValidationError('ФИО должно содержать минимум 5 символов.')
        return full_name

    def clean_slug(self):
        slug = self.cleaned_data['slug'].strip().lower()
        if not re.match(r'^[a-z0-9-]+$', slug):
            raise forms.ValidationError(
                'Slug может содержать только латинские буквы, цифры и дефис.'
            )
        if len(slug) < 3:
            raise forms.ValidationError('Slug должен содержать минимум 3 символа.')
        return slug

    def clean_specialty(self):
        specialty = self.cleaned_data['specialty'].strip()
        if len(specialty) < 3:
            raise forms.ValidationError(
                'Специальность должна содержать минимум 3 символа.'
            )
        return specialty

    def clean_experience_years(self):
        years = self.cleaned_data['experience_years']
        if years > 70:
            raise forms.ValidationError('Стаж не может превышать 70 лет.')
        return years

    def clean_order(self):
        order = self.cleaned_data['order']
        if order > 9999:
            raise forms.ValidationError('Порядок слишком большой.')
        return order
