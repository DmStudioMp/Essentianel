# Importar las bibliotecas necesarias
import environ
import os
from pathlib import Path

# Configurar BASE_DIR
BASE_DIR = Path(__file__).resolve().parent.parent

# Inicializar django-environ
env = environ.Env(
    DEBUG=(bool, False)
)

# Detectar entorno: 'development' o 'production'
ENVIRONMENT = env('ENVIRONMENT', default='development')
print(f">>>> ENVIRONMENT: {ENVIRONMENT}")

# Solo lee el archivo .env si estás en desarrollo
if ENVIRONMENT == 'development':
    env.read_env(os.path.join(BASE_DIR, '.env'))
    CORS_ALLOW_ALL_ORIGINS = True  # Para desarrollo
    SESSION_COOKIE_SECURE = False
    CSRF_COOKIE_SECURE = False
    STATIC_URL = '/static/'
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
    STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
    MEDIA_URL = '/media/'
    MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
else:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True  
    USE_X_FORWARDED_HOST = True
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = False  # Traefik se encarga de HTTPS
    SITE_DOMAIN = env('SITE_DOMAIN', default='https://example.com')
    STATIC_URL = '/static/'
    STATIC_ROOT = '/vol/static'
    MEDIA_URL = '/media/'
    MEDIA_ROOT = '/vol/media'

# Configuración de DEBUG
DEBUG = env('DEBUG')

# Configuración de SECRET_KEY
SECRET_KEY = env('SECRET_KEY')

# Configuración de ALLOWED_HOSTS
ALLOWED_HOSTS = env.list('ALLOWED_HOSTS', default=['localhost', '127.0.0.1'])

# Seguridad CSRF
CSRF_TRUSTED_ORIGINS = env.list('CSRF_TRUSTED_ORIGINS', default=[
    "https://example.com",
    "http://localhost:3000",
    "http://127.0.0.1:3000",   
])

# Configuración de aplicaciones instaladas
PREREQ_APPS = [
    'core.apps.CoreConfig',
    'jet',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

PROJECT_APPS = [
    # Agrega aquí tus apps propias
    # Ejemplo:
    # 'blog',
    # 'dashboard',
]

THIRD_PARTY_APPS = [
    'users',
    'rest_framework',
    'corsheaders',
    'rest_framework.authtoken',
    # Agrega otras de terceros si lo requieres
]

INSTALLED_APPS = PREREQ_APPS + PROJECT_APPS + THIRD_PARTY_APPS

# Configuración de la base de datos
# Motor de base de datos: 'postgresql' o 'sqlite3'
DB_ENGINE = env('DB_ENGINE', default='postgresql')

if DB_ENGINE == 'postgresql':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': env('POSTGRES_NAME', default='postgres'),
            'USER': env('POSTGRES_USER', default='postgres'),
            'PASSWORD': env('POSTGRES_PASSWORD', default='password'),
            'HOST': env('POSTGRES_HOST', default='localhost'),
            'PORT': env('POSTGRES_PORT', default='5432'),
        }
    }
elif DB_ENGINE == 'sqlite3':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': env('SQLITE_NAME', default=os.path.join(BASE_DIR, 'db.sqlite3')),
        }
    }
else:
    raise Exception(f"Unknown DB_ENGINE: {DB_ENGINE}")

DATABASE_ROUTERS = ['db_router.SmartDBRouter']

STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}


# Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Configuración de CORS
CORS_ALLOW_METHODS = ("DELETE", "GET", "OPTIONS", "PATCH", "POST", "PUT")
CORS_ALLOWED_ORIGINS = env.list('CORS_ALLOWED_ORIGINS', default=[
    "https://example.com",
    "http://localhost:3000",
    "http://127.0.0.1:3000",
])
CORS_ORIGIN_ALLOW_ALL = False

# Configuración de REST framework
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': ('rest_framework.permissions.AllowAny',),
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
}

# Configuración de URL
ROOT_URLCONF = '<nameproject>.urls'

# Configuración de plantillas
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

# Configuración de WSGI
WSGI_APPLICATION = '<nameproject>.wsgi.application'

AUTH_USER_MODEL = "users.CustomUser"

# Validadores de contraseña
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

# Internacionalización
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

# Clave primaria por defecto
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# CKEditor (si lo vas a usar)
CKEDITOR_IMAGE_BACKEND = "pillow" 
CKEDITOR_UPLOAD_PATH = 'uploads/'
CKEDITOR_CONFIGS = {
    'default': {
        'toolbar': 'full',
        'height': 300,
        'width': 'auto',
    },
}

# Config Stripe 

if STRIPE:
    STRIPE_SECRET_KEY=env.str('STRIPE_SECRET_KEY', default='...')
    STRIPE_WEBHOOK_SECRET=env.str('STRIPE_WEBHOOK_SECRET', default='...')
    STRIPE_PUBLISHABLE_KEY=env.str('STRIPE_PUBLISHABLE_KEY', default='...')

    STRIPE_CHECKOUT_SUCCESS_URL=env.str('STRIPE_CHECKOUT_SUCCESS_URL', default='https://app.tu-dominio.com/billing/success')
    STRIPE_CHECKOUT_CANCEL_URL=env.str('STRIPE_CHECKOUT_CANCEL_URL', default='https://app.tu-dominio.com/billing/cancel')
    STRIPE_PORTAL_RETURN_URL=env.str('STRIPE_PORTAL_RETURN_URL', default='https://app.tu-dominio.com/dashboard')

    STRIPE_API_VERSION=env.str('STRIPE_API_VERSION', default='2020-08-27')    
    STRIPE_ENABLE_METER_API=env.bool('STRIPE_ENABLE_METER_API', default=True)