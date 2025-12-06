from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from vehicles.models import Vehicle
from decimal import Decimal
import urllib.request
from pathlib import Path

class Command(BaseCommand):
    help = 'Carga 10 vehículos de ejemplo con imágenes desde URLs'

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
                'image_url': 'https://mundotuerca.cl/wp-content/uploads/2023/06/precio-bmw-m4-2022-descubre-cuanto-cuesta-6.jpg',
                'image_name': 'bmw_m4.jpg'
            },
            {
                'brand': 'Mercedes-Benz',
                'model': 'AMG GT',
                'year': 2021,
                'price': Decimal('110000.00'),
                'condition': 'used',
                'kilometers': 8500,
                'description': 'Elegante cupé deportivo de lujo, motor V8 con tecnología AMG, equipamiento premium.',
                'image_url': 'https://d2ivfcfbdvj3sm.cloudfront.net/7fc965ab77efe6e0fa62e4ca1ea7673bb25945510a1e3d8e88cb/stills_0640_png/MY2019/13401/13401_st0640_159.png',
                'image_name': 'mercedes_amg.jpg'
            },
            {
                'brand': 'Porsche',
                'model': '911 Carrera',
                'year': 2020,
                'price': Decimal('105000.00'),
                'condition': 'used',
                'kilometers': 15000,
                'description': 'Icónico deportivo alemán, motor boxer, diseño atemporal, rendimiento excepcional.',
                'image_url': 'https://cdn.motor1.com/images/mgl/ElN7N/s1/2020-porsche-911-carrera-s.jpg',
                'image_name': 'porsche_911.jpg'
            },
            {
                'brand': 'Audi',
                'model': 'R8 V10',
                'year': 2019,
                'price': Decimal('98000.00'),
                'condition': 'used',
                'kilometers': 20000,
                'description': 'Superdeportivo de alta performance, motor V10 central trasero, diseño agresivo.',
                'image_url': 'https://cimg0.ibsrv.net/cimg/www.audiworld.com/1600x900_85-1/444/2019-audi-r8-v10-performance-quattro-vegas-yellow-404444.jpg',
                'image_name': 'audi_r8.jpg'
            },
            {
                'brand': 'Tesla',
                'model': 'Model S Plaid',
                'year': 2022,
                'price': Decimal('115000.00'),
                'condition': 'new',
                'kilometers': 5000,
                'description': 'Vehículo eléctrico de performance extrema, aceleración ultra rápida, tecnología futura.',
                'image_url': 'https://i.pinimg.com/originals/37/06/dd/3706dda3a14caac02c2513521d3a8bda.jpg',
                'image_name': 'tesla_model_s.jpg'
            },
            {
                'brand': 'Ferrari',
                'model': '488 GTB',
                'year': 2021,
                'price': Decimal('250000.00'),
                'condition': 'used',
                'kilometers': 3000,
                'description': 'Superdeportivo italiano de lujo, motor V8 turbo, sonido inconfundible, presencia icónica.',
                'image_url': 'https://www.leasevehicles.co.uk/blog/wp-content/uploads/2022/10/Ferrari-488.jpg',
                'image_name': 'ferrari_488.jpg'
            },
            {
                'brand': 'Lamborghini',
                'model': 'Huracán',
                'year': 2020,
                'price': Decimal('240000.00'),
                'condition': 'used',
                'kilometers': 8000,
                'description': 'Superdeportivo italiano radical, motor V10, diseño angular agresivo, experiencia extrema.',
                'image_url': 'https://images.unsplash.com/photo-1568605114967-8130f3a36994?auto=format&fit=crop&w=800&q=80',
                'image_name': 'lamborghini_huracan.jpg'
            },
            {
                'brand': 'Chevrolet',
                'model': 'Camaro SS',
                'year': 2019,
                'price': Decimal('55000.00'),
                'condition': 'used',
                'kilometers': 22000,
                'description': 'Muscle car americano, motor V8 de gran cilindrada, diseño clásico modificado, potencia bruta.',
                'image_url': 'https://i.ytimg.com/vi/iu8uUAZ_AsY/maxresdefault.jpg',
                'image_name': 'chevrolet_camaro.jpg'
            },
            {
                'brand': 'Jaguar',
                'model': 'F-Type',
                'year': 2021,
                'price': Decimal('85000.00'),
                'condition': 'used',
                'kilometers': 12000,
                'description': 'Cupé deportivo británico elegante, motor V6 supercharged, sonido deportivo, estilo refinado.',
                'image_url': 'https://images.unsplash.com/photo-1618405732800-b876ed11b716?auto=format&fit=crop&w=800&q=80',
                'image_name': 'jaguar_ftype.jpg'
            },
            {
                'brand': 'Maserati',
                'model': 'MC20',
                'year': 2022,
                'price': Decimal('220000.00'),
                'condition': 'new',
                'kilometers': 500,
                'description': 'Hiperdeportivo italiano de nueva generación, motor V6 biturbo, tecnología de punta, prestación brutal.',
                'image_url': 'https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=800&q=80',
                'image_name': 'maserati_mc20.jpg'
            },
        ]
        
        self.stdout.write(self.style.WARNING('⏳ Iniciando carga de vehículos con imágenes...\n'))
        
        for d in vehicles_data:
            try:
                # Obtener o crear el vehículo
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
                    # Descargar y guardar la imagen
                    try:
                        image_url = d['image_url']
                        image_name = d['image_name']
                        
                        # Descargar la imagen
                        request = urllib.request.Request(
                            image_url,
                            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
                        )
                        image_data = urllib.request.urlopen(request).read()
                        
                        # Guardar la imagen en el modelo
                        vehicle.image.save(
                            image_name,
                            ContentFile(image_data),
                            save=True
                        )
                        
                        self.stdout.write(
                            self.style.SUCCESS(
                                f'✓ Creado: {vehicle.brand} {vehicle.model} ({vehicle.year}) - Imagen: {image_name}'
                            )
                        )
                    except Exception as e:
                        self.stdout.write(
                            self.style.WARNING(
                                f'⚠ {vehicle.brand} {vehicle.model} creado pero sin imagen: {str(e)}'
                            )
                        )
                else:
                    self.stdout.write(
                        self.style.WARNING(f'⊘ Ya existe: {vehicle.brand} {vehicle.model}')
                    )
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'✗ Error con {d["brand"]} {d["model"]}: {str(e)}')
                )
        
        # Contar vehículos totales
        total = Vehicle.objects.count()
        self.stdout.write(self.style.SUCCESS(f'\n✅ Proceso completado.'))
        self.stdout.write(self.style.SUCCESS(f'📊 Total de vehículos en BD: {total}'))