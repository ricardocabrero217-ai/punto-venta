#!/usr/bin/env python3
"""
Script de configuración inicial del proyecto.
Ejecutar UNA sola vez después de instalar dependencias.
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'punto_venta.settings')

# Agregar el directorio del proyecto al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from tienda.models import Marca, Producto


def setup():
    print("=" * 50)
    print("  Configuración inicial — Punto de Venta")
    print("=" * 50)

    # Crear marcas de ejemplo
    marcas_nombres = ['Coca-Cola', 'Sabritas', 'Gamesa', 'Jarritos', 'Bimbo']
    marcas = {}
    for nombre in marcas_nombres:
        m, created = Marca.objects.get_or_create(nombre=nombre)
        marcas[nombre] = m
        if created:
            print(f"  ✓ Marca creada: {nombre}")

    # Crear productos de ejemplo
    productos_ejemplo = [
        {'nombre': 'Coca-Cola 600ml', 'descripcion': 'Refresco de cola', 'marca': 'Coca-Cola', 'precio': 18},
        {'nombre': 'Sabritas Original', 'descripcion': 'Papas fritas sabor limón', 'marca': 'Sabritas', 'precio': 15},
        {'nombre': 'Galletas Marías', 'descripcion': 'Galletas simples', 'marca': 'Gamesa', 'precio': 17},
        {'nombre': 'Refresco Jarritos', 'descripcion': 'De limón', 'marca': 'Jarritos', 'precio': 20},
    ]
    for datos in productos_ejemplo:
        p, created = Producto.objects.get_or_create(
            nombre=datos['nombre'],
            defaults={
                'descripcion': datos['descripcion'],
                'marca': marcas[datos['marca']],
                'precio': datos['precio'],
            }
        )
        if created:
            print(f"  ✓ Producto creado: {p.nombre}")

    # Crear superusuario si no existe
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@ejemplo.com',
            first_name='Administrador',
        )
        print("\n  ✓ Usuario administrador creado:")
        print("      Usuario  : admin")
        print("      Contraseña: admin123")
        print("  ⚠  Cambia la contraseña en producción.")
    else:
        print("  ℹ  El usuario 'admin' ya existe.")

    print("\n  ✓ Configuración completada.\n")


if __name__ == '__main__':
    setup()
