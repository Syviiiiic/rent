from django.contrib import admin
from .models import Apartment, ApartmentImage

class ApartmentImageInline(admin.TabularInline):
    model = ApartmentImage
    extra = 1

@admin.register(Apartment)
class ApartmentAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'city', 'rooms', 'price', 'status', 'created_at']
    list_filter = ['status', 'city', 'rooms']
    search_fields = ['title', 'address', 'city']
    inlines = [ApartmentImageInline]

@admin.register(ApartmentImage)
class ApartmentImageAdmin(admin.ModelAdmin):
    list_display = ['apartment', 'is_main', 'order']
