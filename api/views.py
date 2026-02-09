from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from project.models import Filial, Company, Facility, RoomType
from api.serializers import FilialSerializer, CompanySerializer, FacilitySerializer, RoomTypeSerializer
from rest_framework import permissions


class FilialViewSet(viewsets.ModelViewSet):
    queryset = Filial.objects.all()
    serializer_class = FilialSerializer
    permission_classes = [permissions.IsAdminUser]
    # permission_classes = [IsAdminOrReadOnly]

    # def get_queryset(self):
    #     queryset = Filial.objects.all()
    #     company = self.request.query_params.get("company")
        # if company:
        #     queryset = queryset.filter(company__name__icontains=company)
        # return queryset

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    permission_classes = [permissions.IsAdminUser]
    serializer_class = CompanySerializer
    # permission_classes = [IsAdminOrReadOnly]


class FacilityViewSet(viewsets.ModelViewSet):
    queryset = Facility.objects.all()
    serializer_class = FacilitySerializer
    permission_classes = [permissions.IsAdminUser]
    # permission_classes = [IsAdminOrReadOnly]


class RoomTypeViewSet(viewsets.ModelViewSet):
    queryset = RoomType.objects.all()
    serializer_class = RoomTypeSerializer
    permission_classes = [permissions.IsAdminUser]
    # permission_classes = [IsAdminOrReadOnly]
