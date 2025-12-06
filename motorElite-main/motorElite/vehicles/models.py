from django.db import models

class Vehicle(models.Model):
    """Modelo para representar un vehículo en la concesionaria Motor Elite"""
    
    CONDITION_CHOICES = [
        ('new', 'Nuevo'),
        ('used', 'Usado'),
        ('refurbished', 'Recondicionado'),
    ]

    # Atributos del vehículo
    brand = models.CharField(
        max_length=100,
        verbose_name="Marca",
        help_text="Marca del vehículo (ej: BMW, Mercedes, Porsche)"
    )
    model = models.CharField(
        max_length=100,
        verbose_name="Modelo",
        help_text="Modelo específico del vehículo"
    )
    year = models.IntegerField(
        verbose_name="Año",
        help_text="Año de fabricación"
    )
    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        verbose_name="Precio",
        help_text="Precio en dólares"
    )
    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES,
        default='used',
        verbose_name="Condición",
        help_text="Estado del vehículo"
    )
    kilometers = models.IntegerField(
        verbose_name="Kilómetros",
        help_text="Kilómetros recorridos"
    )
    description = models.TextField(
        verbose_name="Descripción",
        help_text="Descripción detallada del vehículo",
        blank=True
    )
    image = models.ImageField(
        upload_to='vehicles/',
        verbose_name="Imagen",
        help_text="Foto principal del vehículo"
    )

    # Atributos de auditoría (obligatorios)
    created = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación",
        help_text="Fecha y hora en que se creó el registro"
    )
    updated = models.DateTimeField(
        auto_now=True,
        verbose_name="Fecha de Actualización",
        help_text="Fecha y hora de la última actualización"
    )

    class Meta:
        ordering = ['-created']
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"
        indexes = [
            models.Index(fields=['-created']),
            models.Index(fields=['brand', 'model']),
        ]

    def __str__(self):
        """Representación en string del modelo"""
        return f"{self.brand} {self.model} ({self.year})"

    def get_price_display(self):
        """Retorna el precio formateado"""
        return f"${self.price:,.2f}"