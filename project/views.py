from django.shortcuts import render
from .models import Filial
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, IsAuthenticatedOrReadOnly, BasePermission
from rest_framework.authentication import TokenAuthentication
from api.serializers import FilialSerializer

def index(request):
    data = Filial.objects.all()
    return render(request, 'index.html', {"data": data})