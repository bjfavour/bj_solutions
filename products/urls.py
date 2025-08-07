from django.urls import path
from .views import AffiliateProductListView

urlpatterns = [
    path('affiliate-products/', AffiliateProductListView.as_view(), name='affiliate-products'),
]
