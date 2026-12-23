from django.views.generic import TemplateView


class MainPageView(TemplateView):
    template_name = 'main/main.html'


class ContactsView(TemplateView):
    template_name = 'main/contacts.html'
