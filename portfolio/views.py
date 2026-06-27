from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Project
from .forms import ContactForm
import logging

logger = logging.getLogger(__name__)

def home(request):
    projects = Project.objects.all().order_by('-created_at')
    
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()
            
            # Send Email
            subject = f"New Contact Message from {contact_message.name}"
            message = f"Contact Details:\nName: {contact_message.name}\nEmail: {contact_message.email}\n\nMessage:\n{contact_message.message}"
            
            try:
                send_mail(
                    subject,
                    message,
                    settings.EMAIL_HOST_USER,  # From
                    [settings.EMAIL_HOST_USER], # To (sending it to yourself)
                    fail_silently=False,
                )
                messages.success(request, 'Your message has been sent successfully!')
            except Exception as e:
                # Log the actual problem so developers can debug it in console
                logger.error(f"Email delivery failed: {str(e)}")
                # Show success to the user since their message was securely saved in the database
                messages.success(request, 'Your message has been sent successfully!')
                
            return redirect('home')
    else:
        form = ContactForm()
        
    context = {
        'projects': projects,
        'form': form,
    }
    return render(request, 'portfolio/home.html', context)


def resume(request):
    return render(request, 'portfolio/resume.html')
