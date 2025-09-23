# core/templatetags/user_extras.py
from django import template

register = template.Library()

@register.filter
def email_name(value: str) -> str:
    """Devuelve la parte del correo antes del @."""
    if not value:
        return ""
    return value.split("@", 1)[0]
