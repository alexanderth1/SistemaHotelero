from django.contrib import admin
from .models import Cliente, Habitacion, Reserva

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('cedula', 'user', 'telefono')
    search_fields = ('cedula',)

@admin.register(Habitacion)
class HabitacionAdmin(admin.ModelAdmin):
    list_display = ('numero', 'tipo', 'precio', 'disponible')
    list_filter = ('tipo', 'disponible')

admin.site.register(Reserva)