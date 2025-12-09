from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['fio', 'email', 'text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Ваш отзыв...'}),
        }