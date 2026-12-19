from rest_framework import serializers
from .models import Feedback


class android_serializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = '__all__'