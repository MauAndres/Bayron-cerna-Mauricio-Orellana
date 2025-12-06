from django.urls import path
from .views import VehicleAPIView

app_name = 'api'

urlpatterns = [
    path('vehicles/', VehicleAPIView.as_view(), name='vehicle_list_create'),
]
