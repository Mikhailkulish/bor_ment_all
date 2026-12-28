from django import template

register = template.Library()


@register.filter
def media_filter(value):
    if not value:
        return ''
    if hasattr(value, 'url'):
        return value.url
    return f'/media/{value}'


@register.filter
def is_admin(user):
    if not user.is_authenticated:
        return False
    return (
        user.is_staff
        or user.is_superuser
        or user.groups.filter(name='Администраторы').exists()
    )
