from django.shortcuts import render

from rest_framework.viewsets import ModelViewSet

from .models import Notification
from .serializers import NotificationSerializer


class NotificationViewSet(ModelViewSet):

    queryset = Notification.objects.all()

    serializer_class = NotificationSerializer
