"""
Forms for the experiences app.
"""
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import InterviewExperience

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email'
        })
    )
    first_name = forms.CharField(
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'First name'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Last name'
        })
    )
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Username'
        })
        self.fields['password1'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Password'
        })
        self.fields['password2'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user


class InterviewExperienceForm(forms.ModelForm):
    class Meta:
        model = InterviewExperience
        fields = ['company_name', 'role', 'interview_date', 'difficulty', 'rounds', 'questions', 'tips', 'result']
        widgets = {
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Company name'
            }),
            'role': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Job role/position'
            }),
            'interview_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'difficulty': forms.Select(attrs={
                'class': 'form-control'
            }),
            'rounds': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1'
            }),
            'questions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'List the questions asked in the interview'
            }),
            'tips': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Share tips and suggestions for this interview'
            }),
            'result': forms.Select(attrs={
                'class': 'form-control'
            }),
        }
