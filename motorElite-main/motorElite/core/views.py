# Importa el método render
from django.shortcuts import render

# Importa TemplateView, una vista genérica de Django
from django.views.generic import TemplateView

# Importa el modelo Vehicle para traer los datos de la BD
from vehicles.models import Vehicle


# ----------------------------
# VISTAS BASADAS EN CLASES
# ----------------------------

class HomeView(TemplateView):
    # Indica qué template se va a renderizar cuando el usuario acceda a esta vista
    template_name = 'core/pages/home.html'


class AboutView(TemplateView):
    # Muestra el template "about.html"
    template_name = 'core/pages/about.html'





class FAQView(TemplateView):
    # Muestra el template "faq.html"
    template_name = 'core/pages/faq.html'

def custom_404(request, exception=None):
    return render(request, 'core/404.html', status=404)
