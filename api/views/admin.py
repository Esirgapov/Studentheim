from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from api.permissions import IsAdminOrReadOnly
from project.models import Filial
from api.serializers.filial import FilialSerializer

class FilialAdminView(generics.ListCreateAPIView):
    serializer_class = FilialSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsAdminOrReadOnly]

    def get_queryset(self):
        return Filial.objects.all()
