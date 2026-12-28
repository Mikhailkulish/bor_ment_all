from django.contrib.auth.models import Group, Permission
from django.core.management import BaseCommand


class Command(BaseCommand):
    help = 'Создаёт группу «Администраторы» с правами на услуги, врачей и записи'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Администраторы')

        codenames = [
            # услуги
            'add_service', 'change_service', 'delete_service', 'view_service',
            # врачи
            'add_doctor', 'change_doctor', 'delete_doctor', 'view_doctor',
            # записи
            'add_appointment', 'change_appointment', 'delete_appointment', 'view_appointment',
        ]

        permissions = Permission.objects.filter(codename__in=codenames)
        group.permissions.set(permissions)

        self.stdout.write(self.style.SUCCESS(
            f'Группа «{group.name}» создана/обновлена, прав: {permissions.count()}'
        ))
