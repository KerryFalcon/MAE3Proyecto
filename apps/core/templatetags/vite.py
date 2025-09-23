import json
from pathlib import Path
from django import template
from django.conf import settings
from django.utils.safestring import mark_safe

register = template.Library()

MANIFEST_PATH = Path(settings.BASE_DIR) / 'archivos_estaticos' / 'dist' / 'manifest.json'
ASSETS_BASE = '/static/dist/'

@register.simple_tag
def vite(entry_file: str = 'frontend/js/app.js'):
    try:
        with open(MANIFEST_PATH, 'r', encoding='utf-8') as f:
            manifest = json.load(f)
    except FileNotFoundError:
        if getattr(settings, 'DEBUG', False):
            dev_url = 'http://127.0.0.1:3000/{}'.format(entry_file)
            return mark_safe('<script type="module" src="{}"></script>'.format(dev_url))
        return mark_safe('<!-- vite manifest.json not found at {} -->'.format(MANIFEST_PATH))

    entry = None
    if entry_file in manifest:
        entry = manifest[entry_file]
    else:
        name_key = Path(entry_file).stem  # 'app.js' -> 'app'
        if name_key in manifest:
            entry = manifest[name_key]
        else:
            for k, v in manifest.items():
                if isinstance(v, dict) and v.get('isEntry'):
                    entry = v
                    break

    if not entry:
        if getattr(settings, 'DEBUG', False):
            dev_url = 'http://127.0.0.1:3000/{}'.format(entry_file)
            return mark_safe('<script type="module" src="{}"></script>'.format(dev_url))
        return mark_safe('<!-- vite entry not found for {} -->'.format(entry_file))
    tags = []

    for css in entry.get('css', []):
        href = f"{ASSETS_BASE}{css}"
        tags.append(f'<link rel="stylesheet" href="{href}">')

    for dep in entry.get('imports', []):
        dep_entry = manifest.get(dep)
        if dep_entry and 'file' in dep_entry:
            dep_file = f"{ASSETS_BASE}{dep_entry['file']}"
            tags.append(f'<link rel="modulepreload" href="{dep_file}">')

    if 'file' in entry:
        src = f"{ASSETS_BASE}{entry['file']}"
        tags.append(f'<script type="module" src="{src}"></script>')

    return mark_safe('\n'.join(tags))


@register.filter(name='to_json')
def to_json(value):
    try:
        return mark_safe(json.dumps(value, ensure_ascii=False))
    except Exception:
        return mark_safe('null')
