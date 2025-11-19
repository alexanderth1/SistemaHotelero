from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .forms import RegistroClienteForm, HabitacionForm
from .models import Habitacion

# --- AUTENTICACIÓN ---

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('menu')
    if request.method == 'POST':
        form = RegistroClienteForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido {user.first_name}!')
            return redirect('menu')
    else:
        form = RegistroClienteForm()
    return render(request, 'auth/signup.html', {'form': form})

@login_required
def menu_view(request):
    return render(request, 'menu.html')

# --- CRUD HABITACIONES ---

@login_required
def habitacion_list(request):
    habitaciones = Habitacion.objects.all()
    return render(request, 'habitaciones/lista.html', {'habitaciones': habitaciones})

@login_required
def habitacion_create(request):
    if request.method == 'POST':
        form = HabitacionForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Habitación creada.')
            return redirect('habitacion_list')
    else:
        form = HabitacionForm()
    return render(request, 'habitaciones/form.html', {'form': form, 'titulo': 'Nueva Habitación'})

# 👇 ESTAS ERAN LAS FUNCIONES QUE FALTABAN 👇

@login_required
def habitacion_update(request, pk):
    habitacion = get_object_or_404(Habitacion, pk=pk)
    if request.method == 'POST':
        form = HabitacionForm(request.POST, instance=habitacion)
        if form.is_valid():
            form.save()
            messages.success(request, 'Habitación actualizada.')
            return redirect('habitacion_list')
    else:
        form = HabitacionForm(instance=habitacion)
    return render(request, 'habitaciones/form.html', {'form': form, 'titulo': 'Editar Habitación'})

@login_required
def habitacion_delete(request, pk):
    habitacion = get_object_or_404(Habitacion, pk=pk)
    if request.method == 'POST':
        habitacion.delete()
        messages.success(request, 'Habitación eliminada.')
        return redirect('habitacion_list')
    # Asegúrate de tener el template 'habitaciones/delete.html'
    return render(request, 'habitaciones/delete.html', {'habitacion': habitacion})