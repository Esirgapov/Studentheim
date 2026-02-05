from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import FacilityViewSet, CompanyViewSet, FilialViewSet, RoomTypeViewSet
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
router = DefaultRouter()
router.register(r'filials', FilialViewSet)
router.register(r'companies', CompanyViewSet)
router.register(r'facilities', FacilityViewSet)
router.register(r'rooms', RoomTypeViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    # Красивый интерфейс Swagger
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # Альтернативный интерфейс Redoc
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]