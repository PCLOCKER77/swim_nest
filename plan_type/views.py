from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet

from .models import PlanType
from .serializers import PlanTypeSerializer


class PlanTypeViewSet(ModelViewSet):

    queryset = PlanType.objects.all()

    serializer_class = PlanTypeSerializer
