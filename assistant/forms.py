"""
Forms for the assistant app.
"""
from django import forms

class ChatMessageForm(forms.Form):
    message = forms.CharField(
        label='Your Message',
        max_length=1000,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ask me anything about interviews, companies, or preparation tips...',
            'id': 'chat-input'
        })
    )
