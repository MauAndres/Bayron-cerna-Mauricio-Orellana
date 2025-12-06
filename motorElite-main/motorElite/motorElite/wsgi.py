# Importa el módulo os, que permite interactuar con las variables de entorno del sistema
import os

# Importa la función get_wsgi_application, que crea la aplicación WSGI de Django
from django.core.wsgi import get_wsgi_application

# Establece una variable de entorno por defecto llamada DJANGO_SETTINGS_MODULE
# que le dice a Django dónde encontrar el archivo de configuración (settings.py) del proyecto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motorElite.settings')

# Crea una instancia de la aplicación WSGI que servirá como punto de entrada
# para que servidores web compatibles con WSGI (ej: Gunicorn, uWSGI) puedan ejecutar Django
application = get_wsgi_application()
