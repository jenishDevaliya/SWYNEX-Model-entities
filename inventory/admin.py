from django.contrib import admin
from .models import InventoryRecord


@admin.register(InventoryRecord)
class InventoryRecordAdmin(admin.ModelAdmin):
    list_display = ("sku", "name", "quantity", "warehouse", "role")
    list_filter = ("warehouse", "role")
    search_fields = ("sku", "name")
