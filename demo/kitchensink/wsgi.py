"""
WSGI config for kitchensink project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/1.10/howto/deployment/wsgi/
"""

import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "kitchensink.settings")

application = get_wsgi_application()
