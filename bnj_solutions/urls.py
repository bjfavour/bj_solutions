from django.contrib import admin
from django.urls import path, include
from django.conf import settings                   # ✅ ADD THIS
from django.conf.urls.static import static         # ✅ ADD THIS

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('accounts.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/', include('products.urls')),
    path('api/', include('commissions.urls')),
    path('api/', include('cashout.urls')),
    path('api/', include('backoffice.urls')),
    path('api/marketing/', include('marketing.urls')),

]

# ✅ Append media file serving during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

