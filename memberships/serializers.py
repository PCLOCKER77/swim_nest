from rest_framework import serializers
from .models import MembershipPlan


class MembershipSerializer(serializers.ModelSerializer):

    class Meta:
        model = MembershipPlan
        fields = '__all__'