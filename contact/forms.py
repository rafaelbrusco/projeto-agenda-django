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
        fields = ['first_name', 'last_name', 'phone',]
        # widgets = {
        #     'first_name': forms.TextInput(attrs={'rows': 2, 'cols': 40}),
        # }

    def clean(self):
        cleaned_data = self.cleaned_data
        first_name = cleaned_data.get('first_name')



        if first_name and len(first_name) < 2:
            self.add_error('first_name', ValidationError('First name must be at least 2 characters long.', code='invalid'))

        if first_name and not first_name.isalpha():
            self.add_error('first_name', ValidationError('First name must contain only letters.', code='invalid'))

        

        return cleaned_data