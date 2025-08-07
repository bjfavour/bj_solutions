from django.urls import path
from .views import register
from .views import login_view, register,  ProfileView, BankDetailView

urlpatterns = [
    path('register/', register, name='register'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('bank-details/', BankDetailView.as_view(), name='bank_details'),
    path('login/', login_view, name='login'),
    
]

