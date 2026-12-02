from .models import Tareas
from .forms import TareasForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm 


@login_required
def usuarios_v(request):
    tareas = Tareas.objects.filter(nombre=request.user)

    return render(request, 'aplicacion/inicio.html', {
        'tareas': tareas
    })


@login_required
def add_tarea(request):
    if request.method == 'POST':
        form = TareasForm(request.POST)
        if form.is_valid():
            tarea = form.save(commit=False)  
            tarea.nombre = request.user     
            tarea.save()
            return redirect('usuarios')
    else:
        form = TareasForm()

    return render(request, 'aplicacion/add_tarea.html', {'form': form})


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'aplicacion/registro.html', {'form': form})


@login_required
def editar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tareas, id=tarea_id, nombre=request.user)

    if request.method == 'POST':
        form = TareasForm(request.POST, instance=tarea)
        if form.is_valid():
            form.save()
            return redirect('usuarios')
    else:
        form = TareasForm(instance=tarea)

    return render(request, 'aplicacion/editar_tarea.html', {'form': form})


@login_required
def borrar_tarea(request, tarea_id):
    tarea = get_object_or_404(Tareas, id=tarea_id, nombre=request.user)

    if request.method == 'POST':
        tarea.delete()
        return redirect('usuarios')

    return render(request, 'aplicacion/borrar_tarea.html', {
        'tarea': tarea
    })


def inicio(request):
    return redirect('usuarios')
