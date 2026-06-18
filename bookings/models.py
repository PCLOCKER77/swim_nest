from django.db import models
from accounts.models import User
from pools.models import Pool
from memberships.models import MembershipPlan
from slots.models import Slot


class Booking(models.Model):

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    )

    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)

    pool = models.ForeignKey('pools.Pool', on_delete=models.CASCADE)

    membership_plan = models.ForeignKey('memberships.MembershipPlan', on_delete=models.CASCADE, null=True, blank=True)
    
    slot = models.ForeignKey('slots.Slot', on_delete=models.CASCADE)

    #payment = models.ForeignKey('payments.Payment', on_delete=models.SET_NULL, null=True, blank=True)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    booking_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:

        indexes = [
            models.Index(
                fields=[
                    'user',
                    'booking_date'
                ]
            )
        ]