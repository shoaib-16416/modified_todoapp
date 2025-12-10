from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from todo.models import Task
from .forms import TaskForm
# Create your views here.
@login_required
def task_list(request):
    status = request.GET.get('status')
    if status == 'completed':
        tasks = Task.objects.filter(completed=True)
    elif status == 'pending':
        tasks = Task.objects.filter(completed=False)
    else:
        tasks = Task.objects.all()
    return render(request, 'todo/task_list.html', {'tasks': tasks})
@login_required
def task_detail(request, task_id):
    task = Task.objects.get(id=task_id)
    return render(request, 'todo/task_detail.html', {'task': task})
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'todo/create_task.html', {'form': form})
@login_required
def update_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)
    return render(request, 'todo/update_task.html', {'form': form, 'task': task})

@login_required
def delete_task(request, task_id):
    task = Task.objects.get(id=task_id)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    else:
        return render(request, 'todo/delete_task.html', {'task': task})
    