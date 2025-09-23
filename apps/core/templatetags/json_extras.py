import json
from django import template
from django.utils.safestring import mark_safe

register = template.Library()

@register.filter(name='to_json')
def to_json(value):
    """Serialize a Python object to a JSON string safe for embedding in HTML attributes."""
    try:
        return mark_safe(json.dumps(value, ensure_ascii=False))
    except Exception:
        return mark_safe('null')
