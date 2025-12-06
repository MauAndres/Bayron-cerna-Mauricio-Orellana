# Importa la clase base AppConfig, que se usa para configurar aplicaciones en Django
from django.apps import AppConfig


# Definición de la configuración de la aplicación "core"
class CoreConfig(AppConfig):
    # Indica el tipo de campo automático por defecto para las claves primarias en los modelos
    # En este caso, BigAutoField crea IDs grandes (entero de 64 bits), útil para bases de datos con muchos registros
    default_auto_field = 'django.db.models.BigAutoField'

    # Nombre de la aplicación, debe coincidir con el nombre del directorio de la app
    name = 'core'

