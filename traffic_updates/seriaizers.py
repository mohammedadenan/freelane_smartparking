from rest_framework import serializers
from .models import TrafficUpdates
class android_serializer(serializers.ModelSerializer):
    class Meta:
        model =TrafficUpdates
        fields = '__all__'