from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # Definimos las opciones para los estados
    ESTADO_PAGO_CHOICES = [
        ('al_dia', 'Al día'),
        ('pendiente', 'Pendiente'),
    ]
    
    ESTADO_CUENTA_CHOICES = [
        ('activa', 'Activa'),
        ('inactiva', 'Inactiva'),
    ]

    # Campos personalizados
    nombre_usuario = models.CharField(max_length=150, unique=True)
    fecha_pago = models.DateField(null=True, blank=True)
    estado_pago = models.CharField(
        max_length=10, 
        choices=ESTADO_PAGO_CHOICES, 
        default='pendiente'
    )
    estado_cuenta = models.CharField(
        max_length=10, 
        choices=ESTADO_CUENTA_CHOICES, 
        default='activa'
    )

    def __str__(self):
        return self.username  