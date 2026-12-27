from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('apartments/', views.apartment_list_view, name='apartment_list'),
    path('apartments/<int:pk>/', views.apartment_detail_view, name='apartment_detail'),
    path('apartments/create/', views.apartment_create_view, name='apartment_create'),
    path('apartments/<int:pk>/edit/', views.apartment_edit_view, name='apartment_edit'),
    path('apartments/<int:pk>/delete/', views.apartment_delete_view, name='apartment_delete'),
    path('apartments/<int:pk>/add-image/', views.add_image_view, name='add_image'),
    path('my-apartments/', views.my_apartments_view, name='my_apartments'),
]
