from django.urls import path
from .views import MainPageView, ContactsView

app_name = 'main'

urlpatterns = [
    path('', MainPageView.as_view(), name='main_page'),
    path('contacts/', ContactsView.as_view(), name='contacts'),
]
