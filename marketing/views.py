from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import MarketingMaterial
from .serializers import MarketingMaterialSerializer

class MarketingMaterialListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        materials = MarketingMaterial.objects.all().order_by('-uploaded_at')
        serializer = MarketingMaterialSerializer(materials, many=True)
        return Response(serializer.data)
