from django import forms
from .models import ContactMessage
from django.core.exceptions import ValidationError

class ContactForm(forms.ModelForm):
    bot_catcher = forms.CharField(
        required=False,
        widget=forms.HiddenInput,
        label="Leave empty"
    )

    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your Name'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Your Email'}),
            'message': forms.Textarea(attrs={'placeholder': 'Your Message', 'rows': 5}),
        }
        
    def clean_bot_catcher(self):
        bot_catcher = self.cleaned_data.get('bot_catcher')
        if len(bot_catcher) > 0:
            raise ValidationError("Bot detected!")
        return bot_catcher
