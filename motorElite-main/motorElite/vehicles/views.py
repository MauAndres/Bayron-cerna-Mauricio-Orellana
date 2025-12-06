from django.views.generic import ListView, DetailView
from django.core.paginator import Paginator
from .models import Vehicle

class VehicleListView(ListView):
    model = Vehicle
    template_name = 'vehicles/vehicle_list.html'
    context_object_name = 'vehicles'
    paginate_by = 6

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filtrado por condición
        condition = self.request.GET.get('condition')
        if condition:
            queryset = queryset.filter(condition=condition)
            
        # Filtrado por año
        year = self.request.GET.get('year')
        if year:
            queryset = queryset.filter(year=year)
            
        return queryset.order_by('-created')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Pasar los parámetros actuales al contexto para mantener el estado del formulario
        context['current_condition'] = self.request.GET.get('condition', '')
        context['current_year'] = self.request.GET.get('year', '')
        # Pasar opciones para el select de años (ejemplo simple)
        context['year_choices'] = range(2025, 2010, -1)
        return context


class VehicleDetailView(DetailView):
    model = Vehicle
    template_name = 'vehicles/vehicle_detail.html'
    context_object_name = 'vehicle'