from django.shortcuts import render
from .models import Project

def project_list(request):
    projects = Project.objects.all()
    context = {
        'projects': projects,
        'title': 'My Projects',
    }
    return render(request, 'projects/project_list.html', context)

def project_detail(request, project_id):
    project = Project.objects.get(id=project_id)
    context = {
        'project': project,
        'title': project.title,
    }
    return render(request, 'projects/project_detail.html', context)