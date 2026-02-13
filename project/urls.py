from django.urls import path, include
from . import views

urlpatterns = [
    path("api/", include('api.urls')),
    path("wihast/filials/", views.index, name="index"),
    path("wihast/filials/<int:pk>/", views.detailed_filial, name='detailed_filial')  
]