from django.urls import path
from .views import CashoutRequestListCreateView

urlpatterns = [
    path('cashout/', CashoutRequestListCreateView.as_view(), name='cashout'),
]
