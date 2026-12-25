from django.core.cache import cache
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from users.mixins import AdminRequiredMixin

from .forms import DoctorForm
from .models import Doctor


CACHE_TIMEOUT = 300


class DoctorListView(ListView):
    model = Doctor
    template_name = 'doctors/doctors_list.html'
    context_object_name = 'doctors'

    def get_queryset(self):
        doctors = cache.get('doctors_list')
        if doctors is None:
            doctors = list(Doctor.objects.filter(is_active=True).values())
            cache.set('doctors_list', doctors, timeout=300)
        return doctors


class DoctorDetailView(DetailView):
    model = Doctor
    template_name = 'doctors/doctor_detail.html'
    context_object_name = 'doctor'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_object(self, queryset=None):
        slug = self.kwargs.get(self.slug_url_kwarg)
        key = f'doctor_detail_{slug}'
        doctor = cache.get(key)
        if doctor is None:
            doctor = super().get_object(queryset)
            cache.set(key, doctor, timeout=CACHE_TIMEOUT)
        return doctor


class DoctorCreateView(AdminRequiredMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'
    success_url = reverse_lazy('doctors:doctors_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete('doctors_list')
        return response


class DoctorUpdateView(AdminRequiredMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('doctors:doctors_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete('doctors_list')
        cache.delete(f'doctor_detail_{form.instance.slug}')
        return response


class DoctorDeleteView(AdminRequiredMixin, DeleteView):
    model = Doctor
    template_name = 'doctors/doctor_confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('doctors:doctors_list')

    def form_valid(self, form):
        slug = self.object.slug
        response = super().form_valid(form)
        cache.delete('doctors_list')
        cache.delete(f'doctor_detail_{slug}')
        return response
