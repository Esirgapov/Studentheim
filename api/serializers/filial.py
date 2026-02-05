from project.models import Filial
from rest_framework import serializers
from api.serializers.facility import FacilitySerializer
from api.serializers.room import RoomTypeSerializer
from api.serializers.company import CompanySerializer


class FilialSerializer(serializers.ModelSerializer):
    company = CompanySerializer(read_only=True)
    facilities = FacilitySerializer(many=True, read_only=True)
    rooms = RoomTypeSerializer(many=True, read_only=True)
    class Meta:
        model = Filial
        fields = ["id", "company", "url", "title", "description", "location", "phone", "email", "photos", "facilities", "rooms"]