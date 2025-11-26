from django.shortcuts import render, get_object_or_404
from .models import Product

def inicio(request):
    return render(request, 'productos/inicio.html')

def catalogo(request):
    productos = Product.objects.all()
    return render(request, 'productos/catalogo.html', {'productos': productos})

def detalle(request, id):
    producto = get_object_or_404(Product, id=id)
    return render(request, 'productos/detalle.html', {'producto': producto})