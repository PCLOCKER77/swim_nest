from django.db import models
from django.db import models


class Attendance(models.Model):

    user = models.ForeignKey(
        'accounts.User',
        on_delete=models.CASCADE
    )

    pool = models.ForeignKey(
        'pools.Pool',
        on_delete=models.CASCADE
    )

    date = models.DateField()

    is_present = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
