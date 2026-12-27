from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'city', 'created_at']
    list_filter = ['role', 'city']
    search_fields = ['username', 'email', 'first_name', 'last_name']
