from django.urls import path
from . import views

urlpatterns = [
    path('', views.realtor_list_view, name='realtor_list'),
    path('<int:pk>/', views.realtor_detail_view, name='realtor_detail'),
    path('dashboard/', views.realtor_dashboard_view, name='realtor_dashboard'),
    path('edit/', views.realtor_edit_view, name='realtor_edit'),
]
