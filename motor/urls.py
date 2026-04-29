from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MotorViewSet

router = DefaultRouter()
router.register(r'moto', MotorViewSet)

urlpatterns = [
    path('', include(router.urls)),
]