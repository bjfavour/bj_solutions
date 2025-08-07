from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Commission
from .serializers import CommissionSerializer

class CommissionSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        commissions = Commission.objects.filter(affiliate=request.user)
        total_earned = commissions.aggregate(total=models.Sum('amount_earned'))['total'] or 0
        serializer = CommissionSerializer(commissions, many=True)

        return Response({
            'total_earned': total_earned,
            'commissions': serializer.data
        })
