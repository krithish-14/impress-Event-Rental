from pathlib import Path
import os

import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "SECRET_KEY",
    "django-insecure-event-rental-dev-key-change-in-production",
)
IS_RENDER = bool(
    os.environ.get("RENDER") or os.environ.get("RENDER_EXTERNAL_HOSTNAME")
)
DEBUG = os.environ.get("DEBUG", "False" if IS_RENDER else "True").lower() in {
    "1",
    "true",
    "yes",
}
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get("ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if host.strip()
]
render_host = os.environ.get("RENDER_EXTERNAL_HOSTNAME", "").strip()
if render_host and render_host not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(render_host)
if ".onrender.com" not in ALLOWED_HOSTS:
    ALLOWED_HOSTS.append(".onrender.com")

CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]
for origin in (
    f"https://{render_host}" if render_host else "",
    "https://impress-event-rental.onrender.com",
):
    if origin and origin not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append(origin)


INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "catalog.apps.CatalogConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "catalog.context_processors.site_info",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

_has_database_url = bool(os.environ.get("DATABASE_URL", "").strip())
_ssl_default = "true" if (IS_RENDER or _has_database_url) else "false"
DATABASES = {
    "default": dj_database_url.config(
        default=(
            f"postgres://{os.environ.get('POSTGRES_USER', 'eventrental')}:"
            f"{os.environ.get('POSTGRES_PASSWORD', 'eventrental')}@"
            f"{os.environ.get('POSTGRES_HOST', '127.0.0.1')}:"
            f"{os.environ.get('POSTGRES_PORT', '5433')}/"
            f"{os.environ.get('POSTGRES_DB', 'event_rental')}"
        ),
        conn_max_age=600,
        ssl_require=os.environ.get("DATABASE_SSL", _ssl_default).lower()
        in {"1", "true", "yes"},
    )
}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedStaticFilesStorage",
    },
}

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

if not DEBUG:
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

AUTHENTICATION_BACKENDS = [
    "catalog.backends.CustomerBackend",
    "django.contrib.auth.backends.ModelBackend",
]

LOGIN_URL = "/login/"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/"

SITE_NAME = "Impress Event Rentals"
SITE_TAGLINE = "Everything Your Event Needs, All in One Place"
SITE_PHONE = "9087210003"
SITE_PHONE_TEL = "+919087210003"
SITE_WHATSAPP = "919087210003"
SITE_EMAIL = "info@impressdecors.com"
SITE_INSTAGRAM = "https://www.instagram.com/impressdecors/"
AMOGA_PHONE = "9840080401"
AMOGA_PHONE_TEL = "+919840080401"
SITE_ADDRESS_LINES = [
    "Industrial Estate, Perungudi,",
    "Chennai, Tamil Nadu 600096",
]
SITE_FOOTER_ADDRESS_LINES = [
    "Industrial Estate, Perungudi,",
    "Chennai, Tamil Nadu 600096",
]
SITE_LOCATIONS = [
    {
        "name": "Impress Decors",
        "lines": [
            "Industrial Estate, Perungudi,",
            "Chennai, Tamil Nadu 600096",
        ],
        "map_url": "https://maps.app.goo.gl/4iDFehky3LVfgLAj8",
        "lat": 12.9583681,
        "lng": 80.2477933,
    },
    {
        "name": "Impress Signature Seating",
        "lines": [
            "Toll Plaza, Sea City Main Road, East Coast Rd,",
            "near Aruna Farm Lane, near Uthandi,",
            "Kannathur Reddy Kuppam, Chennai, Tamil Nadu 603112",
        ],
        "map_url": "https://maps.app.goo.gl/CjLyXTKX1NgrQgUt9",
        "lat": 12.8570903,
        "lng": 80.243592,
    },
]
SITE_MAP_EMBED = (
    "https://www.google.com/maps?q=Impress+Decors@12.9583681,80.2477933&z=15&output=embed"
)
# Maps JavaScript API key (Browser key). Required for the dual-pin Contact map.
GOOGLE_MAPS_API_KEY = os.environ.get("GOOGLE_MAPS_API_KEY", "").strip()
SITE_TAGLINE_LONG = (
    "Your one-stop destination for event rental solutions. From furniture and seating "
    "to tents, stages, lighting and cooling equipment, we bring together the essentials "
    "for occasions of every scale."
)
