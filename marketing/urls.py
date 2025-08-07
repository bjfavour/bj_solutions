from django.urls import path
from .views import MarketingMaterialListView

urlpatterns = [
    path('materials/', MarketingMaterialListView.as_view(), name='marketing-materials'),
]
