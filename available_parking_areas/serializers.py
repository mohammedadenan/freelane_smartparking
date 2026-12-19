from rest_framework import serializers
from .models import AvailableParkingAreas

class android_serializer(serializers.ModelSerializer):
     class Meta:
         model=AvailableParkingAreas
         fields='__all__'