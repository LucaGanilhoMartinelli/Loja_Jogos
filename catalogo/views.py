from django.shortcuts import render, redirect, get_object_or_404
from .models import Jogo
from .forms import JogoForm

from django.http import HttpResponse

def jogo_criar(request):
    if request.method == 'POST':
        form = JogoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('catalogo:ler_jogo')
    else:
        form = JogoForm()
        return render(request,
                      'catalogo/jogo_form.html',
                      {'form' : form,
                      'titulo_pagina': 'Adicionar Contato'})

def ler_jogo(request):
    jogos = Jogo.objects.all().order_by('titulo')
    return render(request,
                  'templates/jogo_lista.html',
                  {'jogos' : jogos})

def contato_teste(request):
    return HttpResponse('<h1>Teste</h1>')

def jogo_detalhes(request, pk):
    contato = get_object_or_404(Jogo, pk=pk)
    return render(request, 'templates/jogo_detalhe.html', {'contato' : contato})

def jogo_editar(request, pk):
    contato = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        form = JogoForm(request.POST, instance=contato)
        if form.is_valid():
            form.save()
            return redirect('catalogo:contato_detalhe', pk=contato.pk)
    else:
        form = JogoForm(instance=contato)
    return render(request,
                  'templates/jogo_form.html',
                  {'form': form, 'contato': contato, 'titulo_pagina': 'Editar'})

def jogo_excluir(request, pk):
    contato = get_object_or_404(Jogo, pk=pk)
    if request.method == "POST":
        contato.delete()
        return redirect('templates/contato_lista')
    return render(request,
                  'templates/jogo_confirma_exclusao.html',
                  {'contato': contato})