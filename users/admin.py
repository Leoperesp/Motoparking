from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'estado_pago', 'estado_cuenta', 'fecha_pago']
    fieldsets = UserAdmin.fieldsets + (
        ('Información de Pago', {'fields': ('estado_pago', 'estado_cuenta', 'fecha_pago')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)