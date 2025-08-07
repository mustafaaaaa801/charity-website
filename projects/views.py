from django.shortcuts import render, get_object_or_404
from .models import Project

def projects_list(request):
    projects = Project.objects.filter(is_active=True)
    context = {
        'projects': projects,
    }
    return render(request, 'projects/list.html', context)

def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id, is_active=True)
    context = {
        'project': project,
    }
    return render(request, 'projects/detail.html', context)

