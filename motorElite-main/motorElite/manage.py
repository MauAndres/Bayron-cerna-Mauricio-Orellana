#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
# ↑ Comentario original: Este archivo sirve como utilidad de línea de comandos para tareas administrativas.

import os   # Permite trabajar con variables y funciones del sistema operativo
import sys  # Maneja argumentos y funcionalidades del intérprete de Python


def main():
    """Run administrative tasks."""
    # ↑ Comentario original: Esta función principal se encarga de ejecutar las tareas administrativas de Django.

    # Establece la variable de entorno DJANGO_SETTINGS_MODULE con la ruta al archivo settings.py del proyecto.
    # Esto le indica a Django qué configuración debe cargar.
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'motorElite.settings')

    try:
        # Importa la función que ejecuta los comandos de administración de Django (ej: runserver, migrate, createsuperuser, etc.)
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # Si Django no está instalado o no se encuentra en el entorno virtual, lanza un error explicativo.
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc

    # Ejecuta los comandos pasados en la línea de comandos (sys.argv) con la utilidad de Django.
    execute_from_command_line(sys.argv)


# Punto de entrada principal del script
if __name__ == '__main__':
    main()

