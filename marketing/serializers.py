from rest_framework import serializers
from .models import MarketingMaterial

class MarketingMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = MarketingMaterial
        fields = ['id', 'title', 'material_type', 'file', 'uploaded_at']
