from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


# --- VALIDACIÓN ---
def validar_cedula(value):
    cedula = str(value)
    if len(cedula) != 10 or not cedula.isdigit():
        raise ValidationError('La cédula debe tener 10 dígitos.')
    if int(cedula[0:2]) > 24:
        raise ValidationError('Provincia inválida.')


# --- 1. CLIENTE ---
class Cliente(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    cedula = models.CharField(max_length=10, unique=True, validators=[validar_cedula])
    telefono = models.CharField(max_length=15)
    direccion = models.TextField()

    # 👇 ESTE ERA EL CAMPO QUE FALTABA Y CAUSABA EL ERROR 👇
    fecha_nacimiento = models.DateField(null=True, blank=True)

    def __str__(self): return self.user.first_name


# --- 2. HABITACIÓN ---
class Habitacion(models.Model):
    TIPOS = [('SIMPLE', 'Simple'), ('DOBLE', 'Doble'), ('SUITE', 'Suite')]
    numero = models.CharField(max_length=5, unique=True)
    tipo = models.CharField(max_length=20, choices=TIPOS)
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    descripcion = models.TextField(blank=True)
    disponible = models.BooleanField(default=True)

    def __str__(self): return f"Habitación {self.numero}"


# --- 3. RESERVA ---
class Reserva(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE)
    fecha_entrada = models.DateField()
    fecha_salida = models.DateField()

    def __str__(self): return f"Reserva {self.id}"