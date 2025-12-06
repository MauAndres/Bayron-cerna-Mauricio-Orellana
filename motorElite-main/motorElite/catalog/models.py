
from django.db import models
from django.utils.translation import gettext_lazy as _

class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name=_("Marca"))
    country = models.CharField(max_length=100, blank=True, verbose_name=_("País de origen"))
    class Meta:
        ordering = ["name"]
        verbose_name = _("Marca")
        verbose_name_plural = _("Marcas")
    def __str__(self): return self.name

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name=_("Categoría"))
    description = models.TextField(blank=True, verbose_name=_("Descripción"))
    class Meta:
        ordering = ["name"]
        verbose_name = _("Categoría")
        verbose_name_plural = _("Categorías")
    def __str__(self): return self.name

class Feature(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name=_("Característica"))
    class Meta:
        ordering = ["name"]
        verbose_name = _("Característica")
        verbose_name_plural = _("Características")
    def __str__(self): return self.name

class VehicleProfile(models.Model):
    vehicle = models.OneToOneField('vehicles.Vehicle', on_delete=models.CASCADE, related_name='profile', verbose_name=_("Vehículo"))
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT, related_name='vehicles', verbose_name=_("Marca"))
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='vehicles', verbose_name=_("Categoría"))
    features = models.ManyToManyField(Feature, blank=True, related_name='vehicles', verbose_name=_("Características"))
    class Meta:
        verbose_name = _("Perfil de Vehículo")
        verbose_name_plural = _("Perfiles de Vehículo")
    def __str__(self):
        return f"{self.vehicle} → {self.brand} / {self.category}"
