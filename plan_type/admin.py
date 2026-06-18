from django.contrib import admin

from django.contrib import admin

from .models import PlanType


@admin.register(PlanType)
class PlanTypeAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'is_active'
    )

    search_fields = (
        'name',
    )
