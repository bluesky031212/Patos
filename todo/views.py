from django.shortcuts import render, redirect
from todo.models import tarefa

# Create your views here.
def home(request):
    #obter tarefas
    tarefas = tarefa.objects.all().order_by('-data')
    numero = len(tarefas)
    return render(request, "todo/home.html", {"tarefas":tarefas, 'numero':numero})


def eliminar(request,id):
    tarefa1 = tarefa.objects.filter(pk=id)
    tarefa1.delete()
    return redirect("todo:home")

def add(request):
    if request.method=="GET":
        return render(request, 'todo/add.html')
    else:
        nome = request.POST["nome"]
        if nome != "":
            tarefa.objects.create(nome=nome)
        return redirect("todo:home")