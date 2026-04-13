from django.shortcuts import render
from .models import Produto

def home(request):
    return render(request, 'home.html')

def lista_produtos(request):
    produtos_cadastrados = Produto.objects.all()
    
    contexto = {
        'produtos': produtos_cadastrados
    }
    
    return render(request, 'produtos.html', contexto)