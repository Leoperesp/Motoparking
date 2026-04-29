from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet # Asumiendo que crearás una ViewSet para los usuarios

router = DefaultRouter()
# Registramos la ruta para los perfiles de usuario
router.register(r'perfiles', UserViewSet)

urlpatterns = [
    path('', include(router.urls)),
]