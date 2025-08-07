from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Sum

from .models import Commission
from .serializers import CommissionSerializer

class CommissionSummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        commissions = Commission.objects.filter(affiliate=request.user)
        total_earned = commissions.aggregate(total=Sum('amount_earned'))['total'] or 0
        serializer = CommissionSerializer(commissions, many=True)

        # ✅ Add commission count here
        commission_count = commissions.count()

        return Response({
            'total_earned': total_earned,
            'commission_count': commission_count,
            'commissions': serializer.data
        })

