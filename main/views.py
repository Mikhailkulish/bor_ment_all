from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView
from django.contrib import messages

from .forms import ContactForm


class MainPageView(FormView):
    template_name = 'main/main.html'
    form_class = ContactForm
    success_url = reverse_lazy('main:main_page')

    def form_valid(self, form):
        messages.success(self.request, 'Спасибо! Ваше сообщение отправлено.')
        return super().form_valid(form)


class ContactsView(TemplateView):
    template_name = 'main/contacts.html'
