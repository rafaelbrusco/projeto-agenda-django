from django import forms
from contact import models
from django.core.exceptions import ValidationError

class ContactForm(forms.ModelForm):
    first_name = forms.CharField(
        widget=forms.TextInput(
            attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            label='Primeiro nome',
            help_text='Digite seu primeiro nome',
    )


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # self.fields['first_name'].widget.attrs.update(
        #     {'class': 'form-control', 
        #     'placeholder': 'First Name'})


    class Meta:
        model = models.Contact
        fields = ['first_name', 'last_name', 'phone','email',
                   'description','category']
        # widgets = {
        #     'first_name': forms.TextInput(attrs={'rows': 2, 'cols': 40}),
        # }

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