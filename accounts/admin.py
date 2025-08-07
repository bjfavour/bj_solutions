from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, BankDetail

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone', 'is_affiliate', 'is_active')
    list_filter = ('is_affiliate', 'is_active', 'is_staff')
    search_fields = ('username', 'email', 'phone')

admin.site.register(User, CustomUserAdmin)
admin.site.register(BankDetail)

