from django.shortcuts import render, redirect
from todo.models import tarefa

# Create your views here.
def home(request):
    #obter tarefas
    tarefas = tarefa.objects.all()
    numero = len(tarefas)
    return render(request, "todo/home.html", {"tarefas":tarefas, 'numero':numero})


def eliminar(request,id):
    tarefa1 = tarefa.objects.filter(pk=id)
    tarefa1.delete()
    return redirect("todo:home")