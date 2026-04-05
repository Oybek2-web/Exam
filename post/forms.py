from django import forms
from .models import Post, Comment

class CommentForms(forms.ModelForm):
    class Meta:
        model = Comment
        fields = '__all__'
        # widgets = {
        #     'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        #     'video': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        #     'title': forms.TextInput(attrs={'class': 'form-control'}),
        #     'description': forms.Textarea(attrs={'class': 'form-control'}),
        #     'price': forms.NumberInput(attrs={'class': 'form-control'}),
        #     'phone': forms.TextInput(attrs={'class': 'form-control'}),
        # }


class PostForms(forms.ModelForm):
    class Meta:
        model = Comment
        fields = '__all__'