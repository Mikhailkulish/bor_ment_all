from django.contrib.auth.mixins import UserPassesTestMixin


class AdminRequiredMixin(UserPassesTestMixin):
    """Доступ только администраторам (группа «Администраторы» или is_staff)."""

    def test_func(self):
        user = self.request.user
        if not user.is_authenticated:
            return False
        return (
            user.is_staff
            or user.is_superuser
            or user.groups.filter(name='Администраторы').exists()
        )
