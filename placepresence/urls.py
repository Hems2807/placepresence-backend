from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from core.views import PlaceViewSet, VisitViewSet

router = DefaultRouter()
router.register(r'places', PlaceViewSet)
router.register(r'visits', VisitViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]