import json
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter
def json_encode(value):
    """Convert a Python object to JSON."""
    return mark_safe(json.dumps(value))