from django import template

register = template.Library()

@register.filter
def mul(value, arg):
    """Multiplies the argument and the value."""
    return value * arg