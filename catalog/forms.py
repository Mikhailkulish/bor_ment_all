import re

from django import forms
from .models import Service


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = [
            'title',
            'slug',
            'short_description',
            'description',
            'price',
            'image',
            'is_active',
            'order',
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Например, МРТ головного мозга',
            }),
            'slug': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'mri-brain',
            }),
            'short_description': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Краткое описание для карточки',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Подробное описание услуги',
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01',
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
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
            'title': 'Название услуги',
            'slug': 'Slug (латиницей)',
            'short_description': 'Краткое описание',
            'description': 'Подробное описание',
            'price': 'Цена, ₽',
            'image': 'Изображение',
            'is_active': 'Активна',
            'order': 'Порядок',
        }
        help_texts = {
            'slug': 'Используется в URL. Например: mri-brain',
        }

    # ---- Валидация названия ----
    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if len(title) < 3:
            raise forms.ValidationError('Название должно содержать минимум 3 символа.')
        if len(title) > 200:
            raise forms.ValidationError('Название не должно превышать 200 символов.')
        return title

    # ---- Валидация slug ----
    def clean_slug(self):
        slug = self.cleaned_data['slug'].strip().lower()
        if not re.match(r'^[a-z0-9-]+$', slug):
            raise forms.ValidationError(
                'Slug может содержать только латинские буквы, цифры и дефис.'
            )
        if len(slug) < 3:
            raise forms.ValidationError('Slug должен содержать минимум 3 символа.')
        return slug

    # ---- Валидация краткого описания ----
    def clean_short_description(self):
        short_description = self.cleaned_data.get('short_description', '').strip()
        if short_description and len(short_description) < 10:
            raise forms.ValidationError(
                'Краткое описание должно содержать минимум 10 символов (или оставьте поле пустым).'
            )
        return short_description

    # ---- Валидация подробного описания ----
    def clean_description(self):
        description = self.cleaned_data['description'].strip()
        if len(description) < 10:
            raise forms.ValidationError(
                'Подробное описание должно содержать минимум 10 символов.'
            )
        return description

    # ---- Валидация цены ----
    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Цена не может быть отрицательной.')
        if price is not None and price > 10_000_000:
            raise forms.ValidationError('Цена слишком большая.')
        return price

    # ---- Валидация порядка ----
    def clean_order(self):
        order = self.cleaned_data['order']
        if order < 0:
            raise forms.ValidationError('Порядок не может быть отрицательным.')
        if order > 9999:
            raise forms.ValidationError('Порядок слишком большой.')
        return order
