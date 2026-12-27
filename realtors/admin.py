from django.contrib import admin
from .models import RealtorProfile

@admin.register(RealtorProfile)
class RealtorProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'company', 'experience_years', 'rating', 'total_reviews', 'is_verified', 'is_active']
    list_filter = ['is_verified', 'is_active']
    search_fields = ['user__first_name', 'user__last_name', 'company']
