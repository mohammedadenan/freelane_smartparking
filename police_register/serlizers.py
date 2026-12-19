from rest_framework import serializers
from .models import PoliceRegister
class android_serializer(serializers.ModelSerializer):
    class Meta:
        model =PoliceRegister
        fields = '__all__'