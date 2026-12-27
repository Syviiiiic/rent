from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    """Форма создания отзыва"""
    class Meta:
        model = Review
        fields = ['rating', 'text']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Расскажите о вашем опыте работы с риелтором...'}),
        }
