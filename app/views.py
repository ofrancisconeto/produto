from django.shortcuts import render, redirect
from .models import Produto

# Create your views here.
def index(request):
    dados = Produto.listar()
    return render(request, 'index.html', {'dados':dados})

def adicionar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        quantidade = request.POST.get('quantidade')
        imagem = request.FILES.get('imagem')
        Produto.novo(nome, quantidade, imagem)
        return redirect('index')
    return render(request, 'adicionar.html')

def vender(request, id):
    dados =  Produto.objects.get(id=id)
    if request.method == 'POST':
        quantidade = request.POST.get('quantidade')        
        valor = request.POST.get('valor')
        Produto.vender(id, quantidade, valor)
        return redirect('index')
    return render(request, 'vender.html', {'dados':dados})    