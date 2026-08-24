from django.shortcuts import render

def lista(request):

    productos = [
        {'id':1,'nombre':'Notebook', 'precio':599000},
        {'id':2,'nombre':'Monitor', 'precio':238000},
        {'id':3,'nombre':'Teclado', 'precio':24000},
    ]

    datos = {
        'productos': productos
    }

    return render(
        request,
        'productos/lista.html',
        datos,
        )

#la view crea info y la envia al template mediante el diccionario de datos



