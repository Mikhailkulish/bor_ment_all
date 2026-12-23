from django.shortcuts import render, redirect
from django.contrib import messages
from .models import MainPageContent
from .forms import ContactRequestForm


def main_page(request):
    content = MainPageContent.objects.first() or MainPageContent()
    form = ContactRequestForm()

    if request.method == 'POST':
        form = ContactRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Спасибо! Ваше сообщение отправлено.')
            return redirect('main:main_page')

    return render(request, 'main/main.html', {
        'content': content,
        'form': form,
    })
