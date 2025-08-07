from django.contrib import admin
from .models import CashoutRequest

@admin.register(CashoutRequest)
class CashoutRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'requested_amount', 'final_amount', 'approved', 'created_at')
    list_filter = ('approved', 'created_at')
    actions = ['approve_cashouts', 'reject_cashouts']

    def approve_cashouts(self, request, queryset):
        queryset.update(approved=True)
    approve_cashouts.short_description = "Approve selected cashouts"

    def reject_cashouts(self, request, queryset):
        queryset.update(approved=False)
    reject_cashouts.short_description = "Reject selected cashouts"
