from django.urls import path
from .views import (
    ServiceCreateView,
    ServiceDeleteView,
    ServiceDetailView,
    ServiceListView,
    ServiceUpdateView,
)

app_name = 'catalog'

urlpatterns = [
    # публичные
    path('', ServiceListView.as_view(), name='services_list'),
    path('create/', ServiceCreateView.as_view(), name='service_create'),
    path('<slug:slug>/', ServiceDetailView.as_view(), name='service_detail'),
    path('<slug:slug>/edit/', ServiceUpdateView.as_view(), name='service_update'),
    path('<slug:slug>/delete/', ServiceDeleteView.as_view(), name='service_delete'),
]
