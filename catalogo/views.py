from django.shortcuts import render, redirect, get_object_or_404
from .models import Jogo
from .forms import JogoForm

from django.http import HttpResponse

def jogo_criar(request):
    if request.method == 'POST':
        form = JogoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalogo:jogo_lista')
        else:
            return redirect('catalogo:jogo_lista')
    else:
        form = JogoForm()
        return render(request,
                      './jogo_form.html',
                      {'form' : form,
                      'titulo_pagina': 'Adicionar jogo'})

def ler_jogo(request):
    jogos = Jogo.objects.all().order_by('titulo')
    return render(request,
                  './jogo_lista.html',
                  {'jogos' : jogos})

def jogo_teste(request):
    return HttpResponse('<h1>Teste</h1>')

def jogo_editar(request, pk):
    jogo = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        form = JogoForm(request.POST, instance=jogo)
        if form.is_valid():
            form.save()
            return redirect('catalogo:jogo_lista')
    else:
        form = JogoForm(instance=jogo)
    return render(request,
                  './jogo_form.html',
                  {'form': form, 'jogo': jogo, 'titulo_pagina': 'Editar'})

def jogo_excluir(request, pk):
    jogo = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        jogo.delete()
        return redirect('catalogo:jogo_lista')
    return render(request,
                  './jogo_confirma_exclusao.html',
                  {'jogo': jogo})