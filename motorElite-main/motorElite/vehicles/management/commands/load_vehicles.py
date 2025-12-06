from django.core.management.base import BaseCommand
from vehicles.models import Vehicle
from decimal import Decimal

class Command(BaseCommand):
    help = 'Carga 10 vehículos de ejemplo a la base de datos'

    def handle(self, *args, **options):
        vehicles_data = [
            {
                'brand': 'BMW',
                'model': 'M4 Coupé',
                'year': 2022,
                'price': Decimal('95000.00'),
                'condition': 'new',
                'kilometers': 12000,
                'description': 'Potente deportivo con motor V8 biturbo, tracción AWD, interior de lujo con cuero premium.',
                'image': 'vehicles/bmw_m4.jpg'
            },
            {
                'brand': 'Mercedes-Benz',
                'model': 'AMG GT',
                'year': 2021,
                'price': Decimal('110000.00'),
                'condition': 'used',
                'kilometers': 8500,
                'description': 'Elegante cupé deportivo de lujo, motor V8 con tecnología AMG, equipamiento premium.',
                'image': 'vehicles/mercedes_amg.jpg'
            },
            {
                'brand': 'Porsche',
                'model': '911 Carrera',
                'year': 2020,
                'price': Decimal('105000.00'),
                'condition': 'used',
                'kilometers': 15000,
                'description': 'Icónico deportivo alemán, motor boxer, diseño atemporal, rendimiento excepcional.',
                'image': 'vehicles/porsche_911.jpg'
            },
            {
                'brand': 'Audi',
                'model': 'R8 V10',
                'year': 2019,
                'price': Decimal('98000.00'),
                'condition': 'used',
                'kilometers': 20000,
                'description': 'Superdeportivo de alta performance, motor V10 central trasero, diseño agresivo.',
                'image': 'vehicles/audi_r8.jpg'
            },
            {
                'brand': 'Tesla',
                'model': 'Model S Plaid',
                'year': 2022,
                'price': Decimal('115000.00'),
                'condition': 'new',
                'kilometers': 5000,
                'description': 'Vehículo eléctrico de performance extrema, aceleración ultra rápida, tecnología futura.',
                'image': 'vehicles/tesla_model_s.jpg'
            },
            {
                'brand': 'Ferrari',
                'model': '488 GTB',
                'year': 2021,
                'price': Decimal('250000.00'),
                'condition': 'used',
                'kilometers': 3000,
                'description': 'Superdeportivo italiano de lujo, motor V8 turbo, sonido inconfundible, presencia icónica.',
                'image': 'vehicles/ferrari_488.jpg'
            },
            {
                'brand': 'Lamborghini',
                'model': 'Huracán',
                'year': 2020,
                'price': Decimal('240000.00'),
                'condition': 'used',
                'kilometers': 8000,
                'description': 'Superdeportivo italiano radical, motor V10, diseño angular agresivo, experiencia extrema.',
                'image': 'vehicles/lamborghini_huracan.jpg'
            },
            {
                'brand': 'Chevrolet',
                'model': 'Camaro SS',
                'year': 2019,
                'price': Decimal('55000.00'),
                'condition': 'used',
                'kilometers': 22000,
                'description': 'Muscle car americano, motor V8 de gran cilindrada, diseño clásico modificado, potencia bruta.',
                'image': 'vehicles/chevrolet_camaro.jpg'
            },
            {
                'brand': 'Jaguar',
                'model': 'F-Type',
                'year': 2021,
                'price': Decimal('85000.00'),
                'condition': 'used',
                'kilometers': 12000,
                'description': 'Cupé deportivo británico elegante, motor V6 supercharged, sonido deportivo, estilo refinado.',
                'image': 'vehicles/jaguar_ftype.jpg'
            },
            {
                'brand': 'Maserati',
                'model': 'MC20',
                'year': 2022,
                'price': Decimal('220000.00'),
                'condition': 'new',
                'kilometers': 500,
                'description': 'Hiperdeportivo italiano de nueva generación, motor V6 biturbo, tecnología de punta, prestación brutal.',
                'image': 'vehicles/maserati_mc20.jpg'
            },
        ]
        
        for d in vehicles_data:
            vehicle, created = Vehicle.objects.get_or_create(
                brand=d['brand'],
                model=d['model'],
                year=d['year'],
                defaults={
                    'price': d['price'],
                    'condition': d['condition'],
                    'kilometers': d['kilometers'],
                    'description': d['description'],
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'✓ Creado: {vehicle.brand} {vehicle.model}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'⊘ Ya existe: {vehicle.brand} {vehicle.model}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('✓ Proceso completado. Vehículos cargados en la BD.')
        )