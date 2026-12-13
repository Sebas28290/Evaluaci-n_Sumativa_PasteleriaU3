from django.shortcuts import render, redirect
from catalogo.models import Producto, Linea, Encargo
from django.shortcuts import render, get_object_or_404, redirect
from catalogo.forms import EncargoForm, RegistroForm

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

# Create your views here.

def inicio_catalogo(request):
    productos = Producto.objects.filter(disponible=True)
    lineas = Linea.objects.all()

    q = request.GET.get('q', '')
    linea_id = request.GET.get('linea', '')

    if q:
        productos = productos.filter(nombre__icontains=q)
    if linea_id:
        productos = productos.filter(linea_id=linea_id)

    contexto = {
        'productos': productos,
        'lineas': lineas,
        'q': q,
        'linea_id': linea_id,
    }
    return render(request, 'catalogo/catalogo.html', contexto)

def detalle_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk, disponible=True)
    error_stock = None

    if request.method == 'POST':
        if not request.user.is_authenticated:                      
            return redirect('/login/?next=' + request.path)        
        form = EncargoForm(request.POST)
        if producto.stock <= 0:
            error_stock = 'Producto agotado por hoy.'
        elif form.is_valid():
            encargo = form.save(commit=False)
            if encargo.cantidad_unidades > producto.stock:
                error_stock = f'Solo quedan {producto.stock} unidades disponibles'
            else:
                encargo.producto = producto
                encargo.usuario = request.user                    
                encargo.nombre_cliente = request.user.first_name or request.user.username   # NUEVO
                encargo.correo_cliente = request.user.email        
                encargo.save()
                producto.stock -= encargo.cantidad_unidades
                producto.save()
                return redirect('comprobante_encargo', codigo=encargo.codigo)
    else:
        form = EncargoForm()

    contexto = {
        'producto': producto,
        'form': form,
        'error_stock': error_stock,
    }
    return render(request, 'catalogo/detalle.html', contexto)


@login_required
def comprobante_encargo(request, codigo):
    encargo = get_object_or_404(Encargo, codigo=codigo, usuario=request.user)
    return render(request, 'catalogo/comprobante.html', {'encargo': encargo})


@login_required
def mis_encargos(request):
    encargos = Encargo.objects.filter(usuario=request.user).order_by('-fecha_hora_encargo')
    return render(request, 'catalogo/mis_encargos.html', {'encargos': encargos})


def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('/')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})