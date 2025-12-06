from django.contrib import admin
from .models import Vehicle

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'price', 'condition', 'created')
    list_filter = ('condition', 'year', 'created')
    search_fields = ('brand', 'model', 'description')
    readonly_fields = ('created', 'updated')
    fieldsets = (
        ('Información Básica', {
            'fields': ('brand', 'model', 'year', 'condition')
        }),
        ('Detalles del Vehículo', {
            'fields': ('kilometers', 'description', 'price', 'image')
        }),
        ('Auditoría', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )
