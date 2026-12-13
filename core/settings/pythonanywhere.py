"""
Demo hosting on PythonAnywhere's free plan.

The site there is a portfolio demo, not the real marketplace: it runs on the
SQLite file and media folder copied from a local machine, so it looks exactly
like the local demo. Free accounts have no Redis, no Postgres and no outbound
SMS, so cache is in-process, Celery tasks run inline and SMS is only logged.

The frontend reaches it through Vercel rewrites (bhara.xyz/api/* and
bhara.xyz/media/* are forwarded here), so the browser only ever talks to
bhara.xyz and the SameSite=Strict refresh cookie keeps working.

Needs a .env next to manage.py with SECRET_KEY and ALLOWED_HOSTS
(e.g. ALLOWED_HOSTS=yourname.pythonanywhere.com).
"""

from .base import *
from decouple import config

DEBUG = False
SECRET_KEY = config('SECRET_KEY')
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=Csv())

DATABASES = {
  'default': {
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': BASE_DIR / 'db.sqlite3',
  }
}

CACHES = {
  'default': {
    'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
    'LOCATION': 'bhara-demo',
  }
}

CELERY_TASK_ALWAYS_EAGER = True
CELERY_TASK_STORE_EAGER_RESULT = True

SIMPLE_JWT = {
  **SIMPLE_JWT,
  'AUTH_COOKIE_SECURE': True,
}

# Served by PythonAnywhere's static-file mappings (Web tab), not by Django
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# No SMS on a demo: messages are logged, and sign-up codes are always
# OTP_DEBUG_VALUE so visitors can try the full sign-up flow.
ALPHA_SMS_ENABLED = False
DEMO_FIXED_OTP = True

CORS_ALLOWED_ORIGINS = ['https://bhara.xyz']
CSRF_TRUSTED_ORIGINS = ['https://bhara.xyz']

SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_SSL_REDIRECT = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
