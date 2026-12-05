from django.http.response import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .forms import TodoForm
from .models import Todo
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


@login_required   
def home(request):
   #allpost = Todo.objects.all()
   #incompleted_todos = Todo.objects.filter(status = "IN").order_by('-id')
   incompleted_todos = Todo.objects.filter(user=request.user, status = "IN").order_by('-id')
   completed_todos = Todo.objects.filter(status = "CO").order_by('-id')
   #return redirect('home')
   return render(request, 'daytoday/home.html', {'incom': incompleted_todos, 'comptodo': completed_todos})



@login_required
def todo_create(request):
   if request.method == 'POST':
      form = TodoForm(request.POST or None)
      if form.is_valid():
         obj = form.save(commit=False)
         obj.user = request.user
         obj.save()
         return redirect('home')
   else:
         form = TodoForm()
   return render(request, 'daytoday/todo_add.html', {'form':form})

@login_required
def todo_update(request, pk):
   todo = get_object_or_404(Todo, pk=pk)
   form = TodoForm(request.POST or None, instance=todo)
   if form.is_valid():
      form.save()
      return redirect('home')
   return render(request, 'daytoday/edittodo.html', {'form':form, 'todo':todo})

@login_required
def completed_todos(request):
   completed_todos = Todo.objects.filter(user=request.user, status = "CO").order_by('-id')
   return render(request, 'daytoday/completedtodo.html', {'completed_todos':completed_todos})

@login_required
@require_POST
def todo_markcomplete(request, pk):
   todo = get_object_or_404(Todo, pk=pk, user=request.user)
   if todo.status == "IN":

      todo.status = "CO"
      todo.save(update_fields=["status"])
   return redirect('home')

@login_required
def todo_markincomplete(request, pk):
   todo = get_object_or_404(Todo, pk=pk, user=request.user)
   if todo.status == "CO":
      todo.status = "IN"
      todo.save(update_fields=["status"])
   return redirect('completed_todos')

@login_required
@require_POST
def todo_delete(request, pk):
   todo = get_object_or_404(Todo, pk=pk, user=request.user)
   if request.method == 'POST':
      todo.delete()
      return redirect('home')
