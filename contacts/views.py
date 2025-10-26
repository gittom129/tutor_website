from django.shortcuts import render, redirect, get_object_or_404
from .models import Contact
from django.contrib import messages
from contacts.forms import ContactForm
from django.core.mail import send_mail

# Create your views here.
def contact(request):
    if request.method == "POST":
        school_id = request.POST['school_id']
        school = request.POST['school']
        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        message = request.POST['message']
        user_id = request.POST['user_id']
        tutor_email =request.POST['tutor_email']
        if request.user.is_authenticated:
            has_contacted = Contact.objects.all().filter(school_id=school_id, user_id=user_id)
            if has_contacted:
                messages.error(request, "You have already made an inquiry for this school")
                return redirect('schools:school', school_id=school_id)
            contact = Contact(school=school,school_id=school_id, name=name, email=email, phone=phone, message=message, user_id=user_id)
            contact.save()
            #send email
            send_mail(
                'Clinic Inquiry',
                'There has been an inquiry for ' + school + '. Sign into the admin panel for more info',
                'andylau123@gmail.com',
                [tutor_email],
                fail_silently =False
                )
            messages.success(request, "Your request has been submitted, a representative will get back to you soon")
            return redirect('schools:school', school_id=school_id)
        
    
def delete_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    contact.delete()
    return redirect("accounts:dashboard")
    

def edit_contact(request, contact_id):
    contact = get_object_or_404(Contact, pk=contact_id)
    if request.method == "POST":
        form =ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect("accounts:dashboard")
    else:
        form = ContactForm(instance=contact)
    return render(request, "contacts/edit_contact.html", {"form": form, "contact": contact})