from django import template

register = template.Library()


@register.filter
def media_filter(path):
    if not path:
        return ''
    return path.url


@register.filter
def is_admin(user):
    if not user.is_authenticated:
        return False
    return (
        user.is_staff
        or user.is_superuser
        or user.groups.filter(name='Администраторы').exists()
    )
