from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'email', 'age', 'roll_number', 'classroom', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Full name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'name@example.com'}),
            'age': forms.NumberInput(attrs={'min': 0}),
            'roll_number': forms.TextInput(attrs={'placeholder': 'Roll number'}),
            'classroom': forms.TextInput(attrs={'placeholder': 'Classroom'}),
        }
