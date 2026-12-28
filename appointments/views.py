import logging

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.mail import EmailMessage
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from catalog.models import Service
from doctors.models import Doctor
from users.mixins import AdminRequiredMixin

from .forms import (
    AppointmentAdminForm,
    DoctorAppointmentForm,
    ServiceAppointmentForm,
)
from .models import Appointment

logger = logging.getLogger(__name__)


# ---------- Журнал пациента ----------

class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_list.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        return Appointment.objects.filter(user=self.request.user)


# ---------- Запись по услуге ----------

class AppointmentCreateByServiceView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = ServiceAppointmentForm
    template_name = 'appointments/appointment_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.service = get_object_or_404(Service, slug=kwargs['slug'], is_active=True)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.service = self.service
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['target'] = self.service
        context['target_type'] = 'service'
        return context

    def get_success_url(self):
        return reverse_lazy('appointments:appointment_list')


# ---------- Запись к врачу ----------

class AppointmentCreateByDoctorView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = DoctorAppointmentForm
    template_name = 'appointments/appointment_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.doctor = get_object_or_404(Doctor, slug=kwargs['slug'], is_active=True)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.doctor = self.doctor
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['target'] = self.doctor
        context['target_type'] = 'doctor'
        return context

    def get_success_url(self):
        return reverse_lazy('appointments:appointment_list')


# ---------- Отправка результата на почту ----------

class AppointmentSendResultView(LoginRequiredMixin, View):
    """Отправляет результат диагностики пациенту на email."""

    def post(self, request, pk, *args, **kwargs):
        appointment = get_object_or_404(Appointment, pk=pk, user=request.user)

        if not appointment.has_result():
            messages.error(request, 'Результат диагностики ещё не готов.')
            return redirect('appointments:appointment_list')

        subject = 'Результат диагностики — Bor Ment All'
        body_lines = [
            'Здравствуйте!',
            f'Ваш результат по услуге/приёму от {appointment.date} {appointment.time}:',
            '',
        ]
        if appointment.result_text:
            body_lines.append(appointment.result_text)
            body_lines.append('')
        body_lines.append('С уважением, клиника Bor Ment All.')

        email = EmailMessage(
            subject=subject,
            body='\n'.join(body_lines),
            to=[appointment.user.email],
        )

        if appointment.result_file:
            try:
                appointment.result_file.open('rb')
                email.attach(
                    appointment.result_file.name.split('/')[-1],
                    appointment.result_file.read(),
                    'application/octet-stream',
                )
            finally:
                appointment.result_file.close()

        try:
            email.send(fail_silently=False)
        except Exception:
            logger.exception(
                'Не удалось отправить результат на %s', appointment.user.email
            )
            messages.error(request, 'Не удалось отправить письмо. Попробуйте позже.')
            return redirect('appointments:appointment_list')

        appointment.result_sent_at = timezone.now()
        appointment.save(update_fields=['result_sent_at'])
        messages.success(request, 'Результат отправлен на вашу почту.')
        return redirect('appointments:appointment_list')


# ---------- CRUD для администратора ----------

class AppointmentAdminListView(AdminRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_admin_list.html'
    context_object_name = 'appointments'

    def get_queryset(self):
        return Appointment.objects.all()


class AppointmentAdminUpdateView(AdminRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentAdminForm
    template_name = 'appointments/appointment_admin_form.html'
    success_url = reverse_lazy('appointments:appointment_admin_list')


class AppointmentAdminDeleteView(AdminRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'appointments/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointments:appointment_admin_list')
