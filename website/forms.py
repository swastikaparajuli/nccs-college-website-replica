from django import forms
from.models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage #Connects this form to our ContactMessage model.
        fields = ['name', 'email', 'phone', 'subject', 'message']

