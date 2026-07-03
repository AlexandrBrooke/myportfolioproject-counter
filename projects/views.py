from django.shortcuts import render
from .models import Project

def project_list(request):
    """Отображение списка завершенных проектов"""
    projects = Project.objects.filter(status='completed').order_by('-completion_date')
    context = {
        'projects': projects,
        'title': 'Мои проекты'
    }
    return render(request, 'projects/list.html', context)