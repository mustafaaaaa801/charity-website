from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage

def contact_us(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        contact_message = ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        
        messages.success(request, 'تم إرسال رسالتك بنجاح! سنتواصل معك قريباً.')
        return redirect('contact:contact_us')
    
    return render(request, 'contact/contact.html')

