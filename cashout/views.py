from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import CashoutRequest
from .serializers import CashoutRequestSerializer

class CashoutRequestView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = CashoutRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response({"message": "Cashout request submitted"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        requests = CashoutRequest.objects.filter(user=request.user).order_by('-created_at')
        serializer = CashoutRequestSerializer(requests, many=True)
        return Response(serializer.data)
