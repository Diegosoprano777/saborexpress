"""
Configuración de Django para SaborExpress_ADSO
Sistema de Gestión de Pedidos y Restaurante - GAES 5 (ADSO 3293664)
Django + DRF + MySQL 8.4 + phpMyAdmin orquestados con Docker Compose.
"""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent

# Variables leídas desde el archivo .env (inyectado con env_file en docker-compose)
SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-saborexpress-adso-2026')
DEBUG = os.environ.get('DEBUG', '1') == '1'
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'drf_spectacular',
    'pedidos',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'saborexpress_core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'saborexpress_core.wsgi.application'

# Base de datos: SQLite temporal solo en CI (Jenkins) o MySQL 8.4 en Docker Compose
if os.environ.get('USE_SQLITE_CI') == '1':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db_ci.sqlite3',
        }
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.mysql',
            'NAME': os.environ.get('MYSQL_DATABASE', 'db_saborexpress'),
            'USER': os.environ.get('MYSQL_USER', 'saborexpress_admin'),
            'PASSWORD': os.environ.get('MYSQL_PASSWORD', 'SaborPass2026*'),
            # ¡CLAVE! El HOST es el nombre del servicio en docker-compose.yml ('db'), NO 'localhost'
            'HOST': os.environ.get('MYSQL_HOST', 'db'),
            'PORT': os.environ.get('MYSQL_PORT', '3306'),
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'es-co'
TIME_ZONE = 'America/Bogota'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Django REST Framework + Swagger (drf-spectacular)
REST_FRAMEWORK = {
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',
    # Solo JSON plano en el navegador (igual que /api/libros/ del Laboratorio 8)
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
}

SPECTACULAR_SETTINGS = {
    'TITLE': 'SaborExpress_ADSO API',
    'DESCRIPTION': 'API REST para la gestión de órdenes de pedido del restaurante (GAES 5 - ADSO 3293664).',
    'VERSION': '1.0.0',
}
