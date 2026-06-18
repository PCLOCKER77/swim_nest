from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet

from .models import Pool
from .serializers import PoolSerializer


class PoolViewSet(ModelViewSet):

    queryset = Pool.objects.all()

    serializer_class = PoolSerializer
