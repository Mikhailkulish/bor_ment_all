from django.urls import path
from .views import (
    DoctorCreateView,
    DoctorDeleteView,
    DoctorDetailView,
    DoctorListView,
    DoctorUpdateView,
)

app_name = 'doctors'

urlpatterns = [
    path('', DoctorListView.as_view(), name='doctors_list'),
    path('create/', DoctorCreateView.as_view(), name='doctor_create'),
    path('<slug:slug>/', DoctorDetailView.as_view(), name='doctor_detail'),
    path('<slug:slug>/edit/', DoctorUpdateView.as_view(), name='doctor_update'),
    path('<slug:slug>/delete/', DoctorDeleteView.as_view(), name='doctor_delete'),
]
