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

from .forms import ServiceForm
from .models import Service


CACHE_TIMEOUT = 300  # 5 минут


class ServiceListView(ListView):
    model = Service
    template_name = 'catalog/services_list.html'
    context_object_name = 'services'

    def get_queryset(self):
        services = cache.get('services_list')
        if services is None:
            services = list(Service.objects.filter(is_active=True).values())
            cache.set('services_list', services, timeout=300)
        return services


class ServiceDetailView(DetailView):
    model = Service
    template_name = 'catalog/service_detail.html'
    context_object_name = 'service'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'

    def get_object(self, queryset=None):
        slug = self.kwargs.get(self.slug_url_kwarg)
        key = f'service_detail_{slug}'
        service = cache.get(key)
        if service is None:
            service = super().get_object(queryset)
            cache.set(key, service, timeout=CACHE_TIMEOUT)
        return service


class ServiceCreateView(AdminRequiredMixin, CreateView):
    model = Service
    form_class = ServiceForm
    template_name = 'catalog/service_form.html'
    success_url = reverse_lazy('catalog:services_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete('services_list')
        return response


class ServiceUpdateView(AdminRequiredMixin, UpdateView):
    model = Service
    form_class = ServiceForm
    template_name = 'catalog/service_form.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('catalog:services_list')

    def form_valid(self, form):
        response = super().form_valid(form)
        cache.delete('services_list')
        cache.delete(f'service_detail_{form.instance.slug}')
        return response


class ServiceDeleteView(AdminRequiredMixin, DeleteView):
    model = Service
    template_name = 'catalog/service_confirm_delete.html'
    slug_field = 'slug'
    slug_url_kwarg = 'slug'
    success_url = reverse_lazy('catalog:services_list')

    def form_valid(self, form):
        slug = self.object.slug
        response = super().form_valid(form)
        cache.delete('services_list')
        cache.delete(f'service_detail_{slug}')
        return response
