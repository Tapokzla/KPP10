from django.shortcuts import render
from .models import Department, Position, Project, Employee, ProjectExecution

def index(request):
    context = {
        'student_name': 'Бандик Антон Євгенійович',  
        'group_code': 'КІБ-22015б',         
        'departments': Department.objects.all(),
        'positions': Position.objects.all(),
        'projects': Project.objects.all(),
        'employees': Employee.objects.select_related('dept', 'pos').all(),
        'executions': ProjectExecution.objects.select_related('project', 'dept').all(),
    }
    return render(request, 'hr/index.html', context)