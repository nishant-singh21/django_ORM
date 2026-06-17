from django.shortcuts import render
from django.http import HttpResponse
from .models import Contact 

def contact_form(request):
    return render(request, 'contact.html')

def submit_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        message = request.POST.get('message')

        if name and message:
            Contact.objects.create(name=name, message=message)
            return HttpResponse(f"thank  you {name} for your messgae")

        else:
            return HttpResponse("Please provide both name and message.")

    return redirect('contact_form')