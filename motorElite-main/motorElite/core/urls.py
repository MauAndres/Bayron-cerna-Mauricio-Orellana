# Importa la función path para definir rutas dentro de la app
from django.urls import path
# Importa el archivo views.py donde están definidas las vistas (clases o funciones)
from . import views

# Define un "namespace" para las rutas de esta app → útil cuando hay varias apps en el proyecto
app_name = 'core'

# Lista de patrones de URL de la aplicación core
urlpatterns = [
    # Ruta raíz "/" → usa la vista basada en clase HomeView
    # .as_view() convierte la clase en una vista que Django puede manejar
    path('', views.HomeView.as_view(), name='home'),

    # Ruta "/nosotros/" → conecta con AboutView
    # El parámetro name permite referirse a esta ruta desde templates con {% url 'core:about' %}
    path('nosotros/', views.AboutView.as_view(), name='about'),



    # Ruta "/preguntas-frecuentes/" → conecta con FAQView
    path('preguntas-frecuentes/', views.FAQView.as_view(), name='faq'),
]
