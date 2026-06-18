from rest_framework import serializers

from .models import Slot


class SlotSerializer(serializers.ModelSerializer):

    available_seats = serializers.ReadOnlyField()

    class Meta:
        model = Slot
        fields = '__all__'