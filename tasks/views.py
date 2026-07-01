from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
import json
from .models import Project, Task


def board(request, project_id=None):
    projects = Project.objects.all()
    project = None
    tasks_by_status = {}

    if project_id:
        project = get_object_or_404(Project, id=project_id)
    elif projects.exists():
        project = projects.first()

    if project:
        for status, _ in Task.STATUS_CHOICES:
            tasks_by_status[status] = project.tasks.filter(status=status).order_by('priority', 'created_at')

    return render(request, 'board.html', {
        'projects': projects,
        'project': project,
        'tasks_by_status': tasks_by_status,
        'status_labels': dict(Task.STATUS_CHOICES),
        'priority_labels': dict(Task.PRIORITY_CHOICES),
    })


def create_task(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    if request.method == 'POST':
        Task.objects.create(
            project=project,
            title=request.POST.get('title', '').strip(),
            description=request.POST.get('description', '').strip(),
            status=request.POST.get('status', 'todo'),
            priority=request.POST.get('priority', 'medium'),
            assignee=request.POST.get('assignee', '').strip(),
            due_date=request.POST.get('due_date') or None,
        )
    return redirect('board_project', project_id=project_id)


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    project_id = task.project_id
    task.delete()
    return redirect('board_project', project_id=project_id)


@csrf_exempt
@require_POST
def update_task_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    data = json.loads(request.body)
    task.status = data.get('status', task.status)
    task.save()
    return JsonResponse({'ok': True})


def create_project(request):
    if request.method == 'POST':
        p = Project.objects.create(
            name=request.POST.get('name', '').strip(),
            description=request.POST.get('description', '').strip(),
            color=request.POST.get('color', '#6366f1'),
        )
        return redirect('board_project', project_id=p.id)
    return redirect('board')
