from django.contrib import admin

from .models import Slot


@admin.register(Slot)
class SlotAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'pool',
        'start_time',
        'end_time',
        'capacity',
        'booked_count'
    )
