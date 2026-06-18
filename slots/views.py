from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet

from .models import Slot
from .serializers import SlotSerializer


class SlotViewSet(ModelViewSet):

    queryset = Slot.objects.all()

    serializer_class = SlotSerializer
