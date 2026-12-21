from django import forms
from contact import models
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User



class ContactForm(forms.ModelForm):

    picture = forms.ImageField(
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

class RegisterForm(UserCreationForm):
    first_name = forms.CharField(required=True,min_length=3,)
                                #  error_messages={'required': 'Este caaaampo é obrigatório'})
    last_name = forms.CharField(required=True,min_length=3,)
    email = forms.EmailField(required=True)

    class Meta:
        model = models.User
        fields = ['first_name', 'last_name', 'email','username', 'password1', 'password2']

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            self.add_error('email', ValidationError(
            'ja existe este email', code='invalid'))
        return email