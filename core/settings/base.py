from pathlib import Path
from decouple import config, Csv  # python-decouple helps manage configuration settings from environment variables.
from datetime import timedelta
from decimal import Decimal

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=Csv(), default='127.0.0.1,localhost')  # cast=Csv() treats the value as comma-separated values

# Application definition
INSTALLED_APPS = [
  'jazzmin',                                    # must be before django.contrib.admin
  'django.contrib.admin',
  'django.contrib.auth',
  'django.contrib.contenttypes',
  'django.contrib.sessions',
  'django.contrib.messages',
  'django.contrib.staticfiles',
  'rest_framework',
  'rest_framework_simplejwt',
  'rest_framework_simplejwt.token_blacklist',
  'corsheaders',
  'django_filters',
  'core',
  'users',
  'listings',
  'rentals',
  'reviews',
]

JAZZMIN_SETTINGS = {
  'site_title': 'Bhara Admin',
  'site_header': 'Bhara',
  'site_brand': 'Bhara',
  'welcome_sign': 'Bhara Operations Console',
  'copyright': 'Bhara',
  'search_model': ['users.User', 'listings.Product', 'rentals.Rental'],
  'topmenu_links': [
    {'name': 'Site', 'url': '/', 'new_window': True},
    {'name': 'API Health', 'url': '/api/health/', 'new_window': True},
  ],
  'show_sidebar': True,
  'navigation_expanded': True,
  'icons': {
    'auth': 'fas fa-users-cog',
    'users.user': 'fas fa-user',
    'listings.product': 'fas fa-box-open',
    'rentals.rental': 'fas fa-handshake',
    'rentals.paymentrecord': 'fas fa-money-bill-wave',
    'rentals.rentalphoto': 'fas fa-camera',
    'reviews.review': 'fas fa-star',
    'token_blacklist.blacklistedtoken': 'fas fa-ban',
    'token_blacklist.outstandingtoken': 'fas fa-key',
  },
  'default_icon_parents': 'fas fa-folder',
  'default_icon_children': 'fas fa-circle',
  'related_modal_active': True,
  'use_google_fonts_cdn': False,
  'show_ui_builder': False,
  'changeform_format': 'horizontal_tabs',
  'order_with_respect_to': [
    'users', 'listings', 'rentals', 'reviews',
  ],
}

JAZZMIN_UI_TWEAKS = {
  'theme': 'flatly',
  'dark_mode_theme': 'darkly',
  'navbar': 'navbar-dark',
  'sidebar': 'sidebar-dark-primary',
  'accent': 'accent-primary',
  'button_classes': {
    'primary': 'btn-primary',
    'secondary': 'btn-secondary',
    'info': 'btn-info',
    'warning': 'btn-warning',
    'danger': 'btn-danger',
    'success': 'btn-success',
  },
}

MIDDLEWARE = [
  'corsheaders.middleware.CorsMiddleware',  # Adds CORS headers to allow cross-origin requests from allowed domains
  'django.middleware.security.SecurityMiddleware',  # Enforces security settings like HTTPS redirects and security headers
  'whitenoise.middleware.WhiteNoiseMiddleware',  # Serves static files (admin CSS/JS) directly from gunicorn
  'django.contrib.sessions.middleware.SessionMiddleware',  # Creates and manages session data using cookies or database
  'django.middleware.common.CommonMiddleware',  # Handles URL rewriting, content-type parsing, and basic request processing
  'django.middleware.csrf.CsrfViewMiddleware',  # Generates and validates CSRF tokens to prevent cross-site request forgery
  'django.contrib.auth.middleware.AuthenticationMiddleware',  # Attaches user object to request based on session/cookies
  'django.contrib.messages.middleware.MessageMiddleware',  # Manages temporary messages between requests (flash messages)
  'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Adds X-Frame-Options header to prevent clickjacking attacks
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
  {
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [],
    'APP_DIRS': True,
    'OPTIONS': {
      'context_processors': [
        'django.template.context_processors.debug',
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
      ],
    },
  },
]

WSGI_APPLICATION = 'core.wsgi.application'

# Password validation
AUTH_PASSWORD_VALIDATORS = [
  {
    'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
  },
  {
    'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
  },
  {
    'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
  },
  {
    'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
  },
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Dhaka'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Custom User Model
AUTH_USER_MODEL = 'users.User'

# Django REST Framework
REST_FRAMEWORK = {
  'DEFAULT_AUTHENTICATION_CLASSES': (
    'rest_framework_simplejwt.authentication.JWTAuthentication',
  ),
  'DEFAULT_PERMISSION_CLASSES': (
    'rest_framework.permissions.IsAuthenticated',
  ),
  'DEFAULT_RENDERER_CLASSES': [
    'rest_framework.renderers.JSONRenderer',
  ],
  'DEFAULT_PARSER_CLASSES': [
    'rest_framework.parsers.JSONParser',
    'rest_framework.parsers.MultiPartParser',
    'rest_framework.parsers.FormParser',
  ],
}

# Base JWT settings
SIMPLE_JWT = {
  'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
  'REFRESH_TOKEN_LIFETIME': timedelta(days=90),
  'ROTATE_REFRESH_TOKENS': True,
  'BLACKLIST_AFTER_ROTATION': True,
  'AUTH_HEADER_TYPES': ('Bearer',),
  'AUTH_COOKIE': 'refresh_token',
  'AUTH_COOKIE_HTTP_ONLY': True,
  'AUTH_COOKIE_SAMESITE': 'Strict',
}

# OTP Configuration
OTP_TTL_SECONDS = 300         # 5 minutes
OTP_DEBUG_VALUE = '111111'    # only used when DEBUG=True
ALPHA_SMS_API_KEY = config('ALPHA_SMS_API_KEY', default='')

# Login Lockout Configuration
LOGIN_MAX_ATTEMPTS = 5
LOGIN_LOCKOUT_SECONDS = 900   # 15 minutes

# Single source of truth for the platform service fee (deducted from owner payout)
SERVICE_FEE_RATE = Decimal('0.20')

# CORS Configuration
CORS_ALLOWED_ORIGINS = [
  "http://localhost:3000",
  "http://127.0.0.1:3000",
]

CORS_ALLOW_CREDENTIALS = True
