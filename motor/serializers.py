from rest_framework import serializers
from .models import Motor

class MotorSerializer(serializers.ModelSerializer):
    owner_name = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Motor
        fields = [
            'id', 
            'owner', 
            'owner_name', 
            'brand', 
            'model', 
            'plate', 
            'color', 
            'parquing_spot'
        ]
        
    def validate_plate(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("La placa debe tener al menos 6 caracteres.")
        return value.upper()
    
    extra_kwargs = {'owner': {'read_only': True}}