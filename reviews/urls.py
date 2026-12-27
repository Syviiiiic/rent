from django.urls import path
from . import views

urlpatterns = [
    path('create/<int:realtor_pk>/', views.create_review_view, name='create_review'),
    path('edit/<int:pk>/', views.edit_review_view, name='edit_review'),
    path('delete/<int:pk>/', views.delete_review_view, name='delete_review'),
]
