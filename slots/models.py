from django.db import models



class Slot(models.Model):

    pool = models.ForeignKey('pools.Pool', on_delete=models.CASCADE, related_name='slots')

    name = models.CharField(max_length=100)

    start_time = models.TimeField()

    end_time = models.TimeField()

    capacity = models.PositiveIntegerField()

    booked_count = models.PositiveIntegerField(default=0)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def available_seats(self):
        return self.capacity - self.booked_count

    def __str__(self):
        return f"{self.pool.name} - {self.name}"