from django.urls import path
from .views import (
    AppointmentAdminDeleteView,
    AppointmentAdminListView,
    AppointmentAdminUpdateView,
    AppointmentCreateByDoctorView,
    AppointmentCreateByServiceView,
    AppointmentListView,
    AppointmentSendResultView,
)

app_name = 'appointments'

urlpatterns = [
    path('', AppointmentListView.as_view(), name='appointment_list'),
    path('service/<slug:slug>/', AppointmentCreateByServiceView.as_view(),
         name='appointment_by_service'),
    path('doctor/<slug:slug>/', AppointmentCreateByDoctorView.as_view(),
         name='appointment_by_doctor'),
    path('<int:pk>/send-result/', AppointmentSendResultView.as_view(),
         name='send_result'),

    # админские
    path('manage/', AppointmentAdminListView.as_view(), name='appointment_admin_list'),
    path('manage/<int:pk>/edit/', AppointmentAdminUpdateView.as_view(),
         name='appointment_admin_update'),
    path('manage/<int:pk>/delete/', AppointmentAdminDeleteView.as_view(),
         name='appointment_admin_delete'),
]
