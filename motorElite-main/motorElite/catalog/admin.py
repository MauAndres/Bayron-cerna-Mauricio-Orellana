
from django.contrib import admin
from django.contrib.admin.sites import NotRegistered
from .models import Brand, Category, Feature, VehicleProfile
from vehicles.models import Vehicle

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ("name", "country")
    search_fields = ("name", "country")
    ordering = ("name",)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)

@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)

@admin.register(VehicleProfile)
class VehicleProfileAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "brand", "category")
    search_fields = ("vehicle__model", "brand__name", "category__name")
    list_filter = ("brand", "category")
    filter_horizontal = ("features",)


