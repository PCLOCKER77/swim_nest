from django.db import models
from django.utils import timezone


class MembershipPlan(models.Model):

    pool = models.ForeignKey('pools.Pool', on_delete=models.CASCADE)

    plan_type = models.ForeignKey('plan_type.PlanType', on_delete=models.CASCADE)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    duration_days = models.IntegerField()

    benefits = models.JSONField(default=list, blank=True)

    created_at = models.DateTimeField(default=timezone.now)