from django.contrib import admin
from .models import Car, Motorcycle


class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'price')
    search_fields = ('brand',)
    list_filter = ('brand', 'model', 'year')


class MotorcycleAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model', 'year', 'price')
    search_fields = ('brand',)
    list_filter = ('brand', 'model', 'year')


admin.site.register(Car, CarAdmin)       # Car ЭКИ ЖОЛУ КАТТАЛБАЙТ
admin.site.register(Motorcycle, MotorcycleAdmin)
