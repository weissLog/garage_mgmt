from django.contrib import admin
from .models import Vehicle, Car, Motorcycle
# Register your models here.

@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'registration_number')
    search_fields = ('brand', 'model', 'registration_number')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'registration_number', 'number_of_doors')
    search_fields = ('brand', 'model', 'registration_number')

@admin.register(Motorcycle)
class MotorcycleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'registration_number', 'engine')
    search_fields = ('brand', 'model', 'registration_number')