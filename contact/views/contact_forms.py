from django import forms
from django.shortcuts import render
from contact.models import Contact
from django.core.exceptions import ValidationError


class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ['first_name', 'last_name', 'phone', 'email', 'description', 'picture', 'category']

    def clean(self):
        cleaned_data = self.cleaned_data


        self.add_error(None, ValidationError('First name is required.',code='invalid'))

        self.add_error(None, ValidationError('mensagem de erro 2.',code='invalid'))

        return cleaned_data

def create(request):

    if request.method == 'POST':
        context = {
            'forms': ContactForm(data=request.POST, files=request.FILES),
            'site_title': 'Create Contact | Agenda',
        }

        return render(
            request,
            'contact/create.html',
            context,

        )


    context = {
        'forms': ContactForm(),
        'site_title': 'Create Contact | Agenda',
    }

    return render(
        request,
        'contact/create.html',
        context,

    )