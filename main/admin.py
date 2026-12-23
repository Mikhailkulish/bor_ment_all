from django.contrib import admin
from .models import MainPageContent, ContactRequest


@admin.register(MainPageContent)
class MainPageContentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not MainPageContent.objects.exists()


@admin.register(ContactRequest)
class ContactRequestAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'created_at', 'is_processed')
    list_filter = ('is_processed', 'created_at')
    readonly_fields = ('name', 'phone', 'email', 'message', 'created_at')
    search_fields = ('name', 'phone', 'email')
