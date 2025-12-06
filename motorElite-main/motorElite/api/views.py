from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from vehicles.models import Vehicle
import json

@method_decorator(csrf_exempt, name='dispatch')
class VehicleAPIView(View):
    def get(self, request):
        vehicles = Vehicle.objects.all().values(
            'id', 'brand', 'model', 'year', 'price', 'condition', 'kilometers', 'description'
        )
        return JsonResponse(list(vehicles), safe=False)

    def post(self, request):
        try:
            data = json.loads(request.body)
            vehicle = Vehicle.objects.create(
                brand=data.get('brand'),
                model=data.get('model'),
                year=data.get('year'),
                price=data.get('price'),
                condition=data.get('condition', 'used'),
                kilometers=data.get('kilometers'),
                description=data.get('description', '')
            )
            return JsonResponse({
                'id': vehicle.id,
                'message': 'Vehículo creado exitosamente'
            }, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
