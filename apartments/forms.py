from django import forms
from .models import Apartment, ApartmentImage


class ApartmentForm(forms.ModelForm):
    """Форма создания/редактирования квартиры"""
    class Meta:
        model = Apartment
        fields = [
            'title', 'description', 'address', 'city', 'district',
            'rooms', 'floor', 'total_floors', 'area',
            'price', 'deposit',
            'has_furniture', 'has_appliances', 'has_wifi',
            'has_parking', 'pets_allowed', 'realtor'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'district': forms.TextInput(attrs={'class': 'form-control'}),
            'rooms': forms.Select(attrs={'class': 'form-select'}),
            'floor': forms.NumberInput(attrs={'class': 'form-control'}),
            'total_floors': forms.NumberInput(attrs={'class': 'form-control'}),
            'area': forms.NumberInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'deposit': forms.NumberInput(attrs={'class': 'form-control'}),
            'realtor': forms.Select(attrs={'class': 'form-select'}),
        }


class ApartmentImageForm(forms.ModelForm):
    """Форма загрузки фото квартиры"""
    class Meta:
        model = ApartmentImage
        fields = ['image', 'is_main', 'order']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'}),
            'order': forms.NumberInput(attrs={'class': 'form-control'}),
        }


class ApartmentFilterForm(forms.Form):
    """Форма фильтрации квартир"""
    city = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Город'})
    )
    rooms = forms.ChoiceField(
        required=False,
        choices=[('', 'Любое')] + list(Apartment.ROOM_CHOICES),
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    price_min = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'от'})
    )
    price_max = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'до'})
    )
    area_min = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'от'})
    )
    area_max = forms.IntegerField(
        required=False,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'до'})
    )
    has_furniture = forms.BooleanField(required=False)
    has_appliances = forms.BooleanField(required=False)
    pets_allowed = forms.BooleanField(required=False)
