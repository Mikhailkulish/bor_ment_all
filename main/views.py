from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import FormView, TemplateView

from .forms import ContactForm


class MainPageView(TemplateView):
    template_name = 'main/main.html'


class AboutView(TemplateView):
    template_name = 'main/about.html'


class ContactsView(FormView):
    template_name = 'main/contacts.html'
    form_class = ContactForm
    success_url = reverse_lazy('main:contacts')

    def form_valid(self, form):
        messages.success(self.request, 'Спасибо! Ваше сообщение отправлено.')
        return super().form_valid(form)
