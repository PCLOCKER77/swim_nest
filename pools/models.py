from django.db import models
import uuid


class Pool(models.Model):

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    name = models.CharField(max_length=255)

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    pincode = models.CharField(max_length=10)

    latitude = models.FloatField()

    longitude = models.FloatField()

    opening_time = models.TimeField()

    closing_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)
