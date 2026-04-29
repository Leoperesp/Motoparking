from rest_framework import serializers
from .models import CustomUser
from motor.models import Motor # Importamos el modelo de la otra app

class UserMotorSerializer(serializers.ModelSerializer):

    class Meta:
        model = Motor
        fields = ['plate', 'brand', 'parquing_spot']

class CustomUserSerializer(serializers.ModelSerializer):
    # Campo anidado para ver las motos del usuario (usa el related_name='moto')
    motos = UserMotorSerializer(many=True, read_only=True, source='moto')

    class Meta:
        model = CustomUser
        fields = [
            'id', 
            'username', 
            'nombre_usuario', 
            'email', 
            'fecha_pago', 
            'estado_pago', 
            'estado_cuenta',
            'motos' # Incluimos el campo anidado
        ]
        # Campos que el usuario no debería poder editar directamente vía API 
        # (por ejemplo, el estado de pago lo manejaría un admin o un proceso interno)
        read_only_fields = ['estado_pago', 'estado_cuenta']

    def validate_nombre_usuario(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("El nombre de usuario es muy corto.")
        return value