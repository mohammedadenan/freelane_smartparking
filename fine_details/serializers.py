from rest_framework import serializers
from .models import FineDetails


class android_serializer(serializers.ModelSerializer):
    class Meta:
        model = FineDetails
        fields = '__all__'