from django.urls import path
from . import views

urlpatterns = [
    # Menú Principal
    path('menu/', views.menu_view, name='menu'),

    # CRUD Habitaciones
    path('habitaciones/', views.habitacion_list, name='habitacion_list'),
    path('habitaciones/crear/', views.habitacion_create, name='habitacion_create'),
    path('habitaciones/editar/<int:pk>/', views.habitacion_update, name='habitacion_update'),
    path('habitaciones/eliminar/<int:pk>/', views.habitacion_delete, name='habitacion_delete'),
]