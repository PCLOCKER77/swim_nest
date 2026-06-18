from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet

from .models import MembershipPlan
from .serializers import MembershipSerializer


class MembershipViewSet(ModelViewSet):

    queryset = MembershipPlan.objects.all()

    serializer_class = MembershipSerializer
