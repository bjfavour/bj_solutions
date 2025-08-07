from rest_framework import serializers
from .models import CashoutRequest

class CashoutRequestSerializer(serializers.ModelSerializer):
    final_amount = serializers.DecimalField(read_only=True, max_digits=10, decimal_places=2)

    class Meta:
        model = CashoutRequest
        fields = ['id', 'user', 'requested_amount', 'fee', 'final_amount', 'approved', 'created_at']
        read_only_fields = ['fee', 'final_amount', 'approved', 'created_at', 'user']

