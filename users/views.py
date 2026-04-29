from rest_framework import viewsets, permissions
from .models import CustomUser
from .serializers import CustomUserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer
    
    # Esto asegura que solo el dueño del perfil pueda editar sus datos
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Opcional: Si quieres que un usuario normal solo vea su propio perfil
        if self.request.user.is_staff:
            return CustomUser.objects.all()
        return CustomUser.objects.filter(id=self.request.user.id)