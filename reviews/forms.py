from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['name', 'rating', 'text']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'আপনার নাম'}),
            'text': forms.Textarea(attrs={'placeholder': 'আপনার অভিজ্ঞতা লিখুন...', 'rows': 4}),
        }