from django.urls import path
from .views import CommissionSummaryView

urlpatterns = [
    path('my-commissions/', CommissionSummaryView.as_view(), name='my-commissions'),
    path('commission-summary/', CommissionSummaryView.as_view(), name='commission-summary'),
]
