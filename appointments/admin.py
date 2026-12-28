from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'service', 'doctor', 'date', 'time',
        'status', 'has_result', 'result_sent_at', 'created_at',
    )
    list_filter = ('status', 'date', 'doctor', 'service')
    search_fields = ('user__email', 'service__title', 'doctor__full_name')
    readonly_fields = ('created_at', 'result_sent_at')

    @admin.display(boolean=True, description='Есть результат')
    def has_result(self, obj):
        return obj.has_result()
