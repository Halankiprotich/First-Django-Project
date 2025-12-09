# projects/views.py
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Project

@login_required
def project_list(request):
    projects = Project.objects.all()
    context = {'projects': projects, 'title': 'Projects'}
    return render(request, 'projects/project_list.html', context)

@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    context = {'project': project, 'title': project.title}
    return render(request, 'projects/project_detail.html', context)