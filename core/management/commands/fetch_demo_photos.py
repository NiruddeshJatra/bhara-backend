"""
python manage.py fetch_demo_photos — download the demo listing photos.

Reads core/demo_data/photos.json (Wikimedia Commons, free licences, credits
included) and saves each photo to media/demo/. Files already there are skipped.
"""

import io
import json
import time
import urllib.error
import urllib.request
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from PIL import Image, ImageOps

MANIFEST = Path(settings.BASE_DIR) / 'core' / 'demo_data' / 'photos.json'
USER_AGENT = 'demo-photo-fetcher/1.0'
MAX_SIZE = (1200, 900)


def load_manifest():
    """{listing key: [{'file', 'url', 'page', 'author', 'license', ...}]}"""
    if not MANIFEST.exists():
        return {}
    return json.loads(MANIFEST.read_text(encoding='utf-8'))


def download(url, attempts=8):
    """Fetch one file, waiting as long as the server asks when rate limited."""
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    for attempt in range(attempts):
        try:
            return urllib.request.urlopen(request, timeout=60).read()
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503) or attempt == attempts - 1:
                raise
            time.sleep(int(exc.headers.get('Retry-After') or 20) + 2)


class Command(BaseCommand):
    help = 'Download the freely licensed demo photos listed in photos.json.'

    def handle(self, *args, **options):
        target = Path(settings.MEDIA_ROOT) / 'demo'
        target.mkdir(parents=True, exist_ok=True)
        saved = failed = 0
        for photos in load_manifest().values():
            for photo in photos:
                path = target / photo['file']
                if path.exists():
                    continue
                try:
                    image = Image.open(io.BytesIO(download(photo['url'])))
                    image = ImageOps.exif_transpose(image).convert('RGB')
                except (OSError, ValueError) as exc:
                    failed += 1
                    self.stderr.write(f"{photo['file']}: {exc}")
                    continue
                image.thumbnail(MAX_SIZE, Image.LANCZOS)
                image.save(path, 'JPEG', quality=85, optimize=True)
                saved += 1
                time.sleep(0.5)
        self.stdout.write(self.style.SUCCESS(f'{saved} photos saved, {failed} failed.'))
