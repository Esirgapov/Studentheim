from django.urls import path, include
from rest_framework.routers import DefaultRouter
from api.views import FacilityViewSet, CompanyViewSet, FilialViewSet, RoomTypeViewSet
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView, TokenVerifyView

router = DefaultRouter()
router.register(r'filials', FilialViewSet)
router.register(r'companies', CompanyViewSet)
router.register(r'facilities', FacilityViewSet)
router.register(r'rooms', RoomTypeViewSet)

urlpatterns = [
    path("", include(router.urls)),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),    
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),    
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    # Красивый интерфейс Swagger
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    # Альтернативный интерфейс Redoc
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]