from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Donation
from projects.models import Project

def donate(request):
    projects = Project.objects.filter(is_active=True)
    
    if request.method == 'POST':
        donor_name = request.POST.get('donor_name')
        donor_email = request.POST.get('donor_email')
        donor_phone = request.POST.get('donor_phone')
        donation_type = request.POST.get('donation_type')
        amount = request.POST.get('amount')
        description = request.POST.get('description')
        project_id = request.POST.get('project')
        is_anonymous = request.POST.get('is_anonymous') == 'on'
        
        project = None
        if project_id:
            try:
                project = Project.objects.get(id=project_id)
            except Project.DoesNotExist:
                pass
        
        donation = Donation.objects.create(
            donor_name=donor_name,
            donor_email=donor_email,
            donor_phone=donor_phone,
            donation_type=donation_type,
            amount=amount if amount else None,
            description=description,
            project=project,
            is_anonymous=is_anonymous
        )
        
        # تحديث المبلغ المجمع للمشروع إذا كان تبرعاً مالياً
        if donation_type == 'money' and amount and project:
            project.raised_amount += float(amount)
            project.save()
        
        messages.success(request, 'تم إرسال تبرعك بنجاح! شكراً لك على دعمك.')
        return redirect('donations:donate')
    
    context = {
        'projects': projects,
    }
    return render(request, 'donations/donate.html', context)

