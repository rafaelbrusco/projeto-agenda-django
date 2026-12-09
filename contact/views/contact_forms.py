from django import forms
from django.shortcuts import render
from contact.forms import ContactForm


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