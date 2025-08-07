from rest_framework import generics, permissions
from accounts.models import User
from commissions.models import SaleRecord
from cashout.models import CashoutRequest
from .permissions import IsAdminUser
from accounts.serializers import UserSerializer
from commissions.serializers import SaleRecordSerializer
from cashout.serializers import CashoutRequestSerializer

# List all affiliates
class AdminAffiliateListView(generics.ListAPIView):
    queryset = User.objects.filter(is_staff=False)
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]

# List all sales
class AdminSalesListView(generics.ListAPIView):
    queryset = SaleRecord.objects.all().select_related('affiliate', 'product')
    serializer_class = SaleRecordSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]

# List and approve cashouts
class AdminCashoutListUpdateView(generics.ListCreateAPIView):
    queryset = CashoutRequest.objects.all().select_related('user')
    serializer_class = CashoutRequestSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
