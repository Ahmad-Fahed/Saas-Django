import helpers

from typing import Any
from django.conf import settings
from django.core.management.base import BaseCommand

STATICFILES_VENDOR_DIR = getattr(settings, 'STATICFILES_VENDOR_DIR')

VENDOR_STATICFILES = {
    "flowbite.min.css": "https://cdn.jsdelivr.net/npm/flowbite@5.0.0/dist/flowbite.min.css",
    "flowbite.min.js": "https://cdn.jsdelivr.net/npm/flowbite@5.0.0/dist/flowbite.min.js",
    # flowbite.min.js has a sourceMappingURL; ManifestStaticFilesStorage fails collectstatic without it
    "flowbite.min.js.map": "https://cdn.jsdelivr.net/npm/flowbite@5.0.0/dist/flowbite.min.js.map",
}

class Command(BaseCommand):

    def handle(self, *args: Any, **options: Any):
        self.stdout.write("Downloading vendor static files...")

        for name, url in VENDOR_STATICFILES.items():
            out_path = STATICFILES_VENDOR_DIR / name
            dl_success = helpers.download_to_local(url, out_path)
            if dl_success:
                self.stdout.write(self.style.SUCCESS(f"Downloaded {name} to {out_path}"))
            else:
                self.stderr.write(self.style.ERROR(f"Failed to download {name} from {url}"))