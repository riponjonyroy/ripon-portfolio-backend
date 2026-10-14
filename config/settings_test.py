"""
Test settings — uses in-memory SQLite for speed.
Loaded via: python manage.py test --settings=config.settings_test
"""
from .settings import *  # noqa

# Override database to in-memory SQLite for fast test runs
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Suppress logging noise during tests
LOGGING = {
    'version': 1,
    'disable_existing_loggers': True,
}
