from contact.forms import RegisterForm
from django.shortcuts import render, redirect
from django.contrib import messages


def register(request):
    form = RegisterForm()

    # messages.info(request,'um text qualquer')
    # messages.success(request,'um text qualquer')
    # messages.warning(request,'um text qualquer')
    # messages.error(request,'um text qualquer')


    if request.method == 'POST':
        form = RegisterForm(request.POST)
        
        if form.is_valid():
            form.save()
            messages.success(request,'usuario registrado')
            return redirect('contact:index')
        

    return render(request, 'contact/register.html', {'forms': form})