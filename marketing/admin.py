from django.contrib import admin
from .models import MarketingMaterial

@admin.register(MarketingMaterial)
class MarketingMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'material_type', 'uploaded_at')
    list_filter = ('material_type', 'uploaded_at')
