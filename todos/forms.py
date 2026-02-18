from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    """Automatically creates form fields based on the Todo model."""
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed'] # model fields to include in the form
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Enter todo title', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'placeholder': 'Enter description (optional)', 'class': 'form-control', 'rows': 3}),
            'completed': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        } # HTML attributes for better styling