from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Task
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .forms import TaskForm

class TaskListView(ListView):
    model = Task
    template_name = 'tasks/dashboard.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        return Task.objects.all().order_by('-score', 'due_date')

class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')

class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'
    success_url = reverse_lazy('task-list')

class TaskDeleteView(DeleteView):
    model = Task
    success_url = reverse_lazy('task-list')
    template_name = 'tasks/task_confirm_delete.html'

@require_POST
def update_task_status(request, pk):
    task = get_object_or_404(Task, pk=pk)
    status = request.POST.get('status')
    if status in dict(Task.STATUS_CHOICES):
        task.status = status
        task.save()
        return JsonResponse({'status': 'success', 'new_score': task.score})
    return JsonResponse({'status': 'error'}, status=400)
