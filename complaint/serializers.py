from rest_framework import serializers
from .models import Complaints


class android_serializer(serializers.ModelSerializer):
    class Meta:
        model = Complaints
        fields = '__all__'