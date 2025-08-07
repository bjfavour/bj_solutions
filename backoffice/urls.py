from django.urls import path
from .views import AdminAffiliateListView, AdminSalesListView, AdminCashoutListUpdateView

urlpatterns = [
    path('admin/affiliates/', AdminAffiliateListView.as_view()),
    path('admin/sales/', AdminSalesListView.as_view()),
    path('admin/cashouts/', AdminCashoutListUpdateView.as_view()),
]
