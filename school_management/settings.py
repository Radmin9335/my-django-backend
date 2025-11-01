import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# 🔐 بهتره Secret Key رو از متغیر محیطی بخونیم
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'your-secret-key-here')

# 🔹 تو محیط توسعه True، تو Render باید False باشه
DEBUG = os.environ.get('DJANGO_DEBUG', '') != 'False'

ALLOWED_HOSTS = [
    'localhost',
    '127.0.0.1',
    'faradischool.netlify.app',  # Frontend
    '.netlify.app',              # همه Subdomain های Netlify
    os.environ.get('RENDER_EXTERNAL_HOSTNAME', '')  # دامنه Render
]

INSTALLED_APPS = [
    'grappelli',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third party apps
    'rest_framework_simplejwt',
    'rest_framework',
    'corsheaders',

    # Local apps
    'management',
    'import_export',
]

GRAPPELLI_ADMIN_TITLE = "مدیریت مدرسه"
GRAPPELLI_INDEX_DASHBOARD = 'management.dashboard.CustomIndexDashboard'

ADMIN_TOOLS_MEDIA_URL = '/static/'

ADMIN_TOOLS_INDEX_DASHBOARD = 'management.dashboard.CustomIndexDashboard'
ADMIN_TOOLS_APP_INDEX_DASHBOARD = 'admin_tools.dashboard.apps.DefaultAppIndexDashboard'

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',  # حتماً اول لیست باشه
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # برای سرو فایل استاتیک
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'school_management.urls'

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

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 20
}

CORS_ALLOWED_ORIGINS = [
    "https://faradischool.netlify.app",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "https://localhost:3000", 
]

CORS_ALLOW_CREDENTIALS = True

LANGUAGE_CODE = 'fa-ir'
TIME_ZONE = 'Asia/Tehran'
USE_I18N = True
USE_TZ = True

# 🔹 تنظیم فایل‌های استاتیک برای Whitenoise
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
