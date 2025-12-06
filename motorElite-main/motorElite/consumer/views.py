import requests
from django.shortcuts import render
from django.views import View

class ConsumeAPIView(View):
    def get(self, request):
        # URL de la API local
        api_url = 'http://127.0.0.1:8000/api/vehicles/'
        
        vehicles = []
        try:
            # Consumir la API
            response = requests.get(api_url)
            if response.status_code == 200:
                vehicles = response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error al consumir la API: {e}")
            
        return render(request, 'consumer/list.html', {'vehicles': vehicles})
