from django.contrib import admin

from django.contrib import admin

from .models import Pool


@admin.register(Pool)
class PoolAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'city',
        'state',
        'opening_time',
        'closing_time'
    )

    search_fields = (
        'name',
        'city',
        'state'
    )
