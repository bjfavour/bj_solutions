from django.urls import path
from .views import AffiliateProductListView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('affiliate-products/', AffiliateProductListView.as_view(), name='affiliate-products'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
