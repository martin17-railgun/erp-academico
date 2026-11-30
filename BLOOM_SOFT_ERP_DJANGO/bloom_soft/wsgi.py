import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault('DJANGO_SETTINGS_MODULE','bloom_soft.settings')
application=get_wsgi_application()
