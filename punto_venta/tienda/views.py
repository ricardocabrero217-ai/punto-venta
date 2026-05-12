from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Producto, Marca, Venta, DetalleVenta
from .forms import ProductoForm


# ─── Autenticación ────────────────────────────────────────────────────────────

def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')
        messages.error(request, 'Usuario o contraseña incorrectos.')
    return render(request, 'tienda/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


# ─── Pantalla principal ───────────────────────────────────────────────────────

@login_required
def index(request):
    productos = Producto.objects.select_related('marca').all()
    marcas = Marca.objects.all()
    form = ProductoForm()
    return render(request, 'tienda/index.html', {
        'productos': productos,
        'marcas': marcas,
        'form': form,
    })


# ─── Productos ────────────────────────────────────────────────────────────────

@login_required
@require_POST
def agregar_producto(request):
    form = ProductoForm(request.POST, request.FILES)
    if form.is_valid():
        form.save()
        messages.success(request, 'Producto registrado correctamente.')
    else:
        for field, errors in form.errors.items():
            for error in errors:
                messages.error(request, f'{field}: {error}')
    return redirect('index')


@login_required
def lista_productos_json(request):
    """Devuelve los productos en JSON para actualizar la tabla sin recargar."""
    productos = Producto.objects.select_related('marca').values(
        'id', 'nombre', 'descripcion', 'precio',
        'imagen', 'marca__nombre'
    )
    data = []
    for p in productos:
        imagen_url = ''
        if p['imagen']:
            imagen_url = request.build_absolute_uri(f'/media/{p["imagen"]}')
        data.append({
            'id': p['id'],
            'nombre': p['nombre'],
            'descripcion': p['descripcion'],
            'precio': str(p['precio']),
            'marca': p['marca__nombre'] or '',
            'imagen_url': imagen_url,
        })
    return JsonResponse({'productos': data})


# ─── Ventas ───────────────────────────────────────────────────────────────────

@login_required
@require_POST
def vender_producto(request, producto_id):
    """Registra la venta de 1 unidad del producto (llamado desde el modal)."""
    producto = get_object_or_404(Producto, id=producto_id)
    venta = Venta.objects.create(
        usuario=request.user,
        total=producto.precio,
    )
    DetalleVenta.objects.create(
        venta=venta,
        producto=producto,
        cantidad=1,
        precio_unitario=producto.precio,
    )
    return JsonResponse({
        'ok': True,
        'mensaje': f'Venta de "{producto.nombre}" registrada. Total: ${producto.precio}',
        'venta_id': venta.id,
    })
