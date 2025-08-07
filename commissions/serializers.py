from rest_framework import serializers
from .models import Commission, SaleRecord

class CommissionSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)

    class Meta:
        model = Commission
        fields = ['id', 'product_name', 'amount_earned', 'sale_date']

class SaleRecordSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.name', read_only=True)
    affiliate_username = serializers.CharField(source='affiliate.username', read_only=True)

    class Meta:
        model = SaleRecord
        fields = ['id', 'affiliate_username', 'product_name', 'amount', 'commission', 'date_sold']

