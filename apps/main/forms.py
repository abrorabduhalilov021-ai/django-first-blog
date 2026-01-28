from django import forms
from .models import Post, PostReport


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'short_description', 'full_description', 'category', 'preview']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'title of the post'}),
            'short_description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'short_description'}),
            'full_description': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'full_description'}),
            'preview': forms.FileInput(attrs={'class': 'form-control'}),
            'category': forms.Select(attrs={'class': 'form-select'}),
        }

class PostReportForm(forms.ModelForm):
    class Meta:
        model = PostReport
        fields = ['text', 'report_type']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'place-holder': 'Напишите жалобу'
            }),
            'report_type': forms.Select(attrs={
                'class': 'form-select'
            })
        }