from django import forms
from contact import models
from django.core.exceptions import ValidationError

class ContactForm(forms.ModelForm):
    picture = forms.ImageField(
        required=False, 
        widget=forms.FileInput(attrs={'accept': 'image/*', }))
    
    class Meta:
        model = models.Contact
        fields = ['first_name', 'last_name', 'phone','email',
                   'description','category', 'picture']


    def clean(self):
        cleaned_data = super().clean()
        first_name = cleaned_data.get('first_name')
        last_name = cleaned_data.get('last_name')

        if first_name == last_name:
            self.add_error(None, ValidationError('First name and ' \
            'last name cannot be the same.', code='invalid'))

        return cleaned_data

    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')

        return first_name