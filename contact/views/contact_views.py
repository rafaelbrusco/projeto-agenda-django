from django.shortcuts import render, get_object_or_404, redirect
from contact.models import Contact
from django.db.models import Q
from django.http import Http404


def index(request):
    contacts = Contact.objects.\
        filter(show=True)\
        .order_by('-id')[:10]

    context = {
        'contacts': contacts,
        'site_title': 'Contatos | Agenda',
    }

    return render(
        request,
        'contact/index.html',
        context,
    )

def search(request):
    search_value = request.GET.get('q', '').strip()

    if not search_value:
        return redirect('contact:index')

    contacts = Contact.objects.\
        filter(show=True,).\
        filter(
            Q(first_name__icontains=search_value) |
            Q(last_name__icontains=search_value) |
            Q(phone__icontains=search_value) |
            Q(email__icontains=search_value)
        ).order_by('-id')[:10]

    context = {
        'contacts': contacts,
        'site_title': f'Pesquisa por "{search_value}" | Agenda',
    }

    return render(
        request,
        'contact/index.html',
        context,
    )

def contact(request,contact_id):
    # single_contact = Contact.objects.filter(id=contact_id).first()

    # if not single_contact:
    #     raise Http404('Contact not found')

    single_contact = get_object_or_404(Contact, id=contact_id, show=True)

    # single_contact = get_object_or_404(
    #     Contact.objects.filter(id=contact_id))

    context = {
        'contact': single_contact,
        'site_title': single_contact.first_name + ' ' 
            + single_contact.last_name + ' | Agenda',
    }

    return render(
        request,
        'contact/contact.html',
        context,
    )