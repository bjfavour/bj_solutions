from django.urls import path
from .views import CashoutRequestView

urlpatterns = [
    path('cashout/', CashoutRequestView.as_view(), name='cashout-request'),
]
