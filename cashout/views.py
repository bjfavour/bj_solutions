from rest_framework import generics, permissions
from .models import CashoutRequest
from .serializers import CashoutRequestSerializer

class CashoutRequestListCreateView(generics.ListCreateAPIView):
    serializer_class = CashoutRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return CashoutRequest.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
