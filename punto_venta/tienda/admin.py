from django.contrib import admin
from .models import Marca, Producto, Venta, DetalleVenta


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre']
    search_fields = ['nombre']


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre', 'marca', 'precio', 'created_at']
    list_filter = ['marca']
    search_fields = ['nombre', 'descripcion']


class DetalleVentaInline(admin.TabularInline):
    model = DetalleVenta
    extra = 0
    readonly_fields = ['precio_unitario']


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ['id', 'usuario', 'total', 'fecha']
    list_filter = ['usuario', 'fecha']
    inlines = [DetalleVentaInline]
