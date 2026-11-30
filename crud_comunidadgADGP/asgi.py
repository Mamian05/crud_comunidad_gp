"""
ASGI config for crud_comunidadgADGP project.
"""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'crud_comunidadgADGP.settings')

application = get_asgi_application()
