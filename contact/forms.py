from django import forms
from contact import models
from django.core.exceptions import ValidationError

class ContactForm(forms.ModelForm):
    class Meta:
        model = models.Contact
        fields = ['first_name', 'last_name', 'phone', 'email', 'description', 'picture', 'category']

    def clean(self):
        cleaned_data = self.cleaned_data
        first_name = cleaned_data.get('first_name')


        if first_name and len(first_name) < 3:
            self.add_error('first_name', ValidationError('First name must be at least 3 characters long.', code='invalid'))

        if first_name and not first_name.isalpha():
            self.add_error('first_name', ValidationError('First name must contain only letters.', code='invalid'))

        

        return cleaned_data