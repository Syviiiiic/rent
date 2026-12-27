from django import forms
from .models import RealtorProfile


class RealtorProfileForm(forms.ModelForm):
    """Форма редактирования профиля риелтора"""
    class Meta:
        model = RealtorProfile
        fields = [
            'company', 'license_number', 'experience_years',
            'specialization', 'service_areas', 'commission_rate'
        ]
        widgets = {
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'license_number': forms.TextInput(attrs={'class': 'form-control'}),
            'experience_years': forms.NumberInput(attrs={'class': 'form-control'}),
            'specialization': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Аренда квартир, коммерческая недвижимость...'}),
            'service_areas': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Центральный, Западная часть...'}),
            'commission_rate': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.5'}),
        }
