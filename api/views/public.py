from rest_framework import generics
from project.models import Filial
from api.serializers.filial import FilialSerializer

class FilialPublicList(generics.ListAPIView):
    serializer_class = FilialSerializer

    def get_queryset(self):
        return Filial.objects.all()