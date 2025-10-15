from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from tareas.views import TareaViewSet

router = DefaultRouter()
router.register(r'tareas', TareaViewSet, basename='tarea')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/', include(router.urls)),  # incluye versionado
]
