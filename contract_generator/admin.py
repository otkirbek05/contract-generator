from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
# Register your models here.
from .models import CustomUser, Clients, Bank

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'phone_number', 'company_name']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Bank)
admin.site.register(Clients)

