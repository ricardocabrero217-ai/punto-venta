from django import forms
from .models import Producto, Marca


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'marca', 'precio', 'imagen']
        widgets = {
            'nombre': forms.TextInput(attrs={
                'placeholder': 'Nombre del producto',
                'class': 'form-control',
            }),
            'descripcion': forms.TextInput(attrs={
                'placeholder': 'Descripción',
                'class': 'form-control',
            }),
            'marca': forms.Select(attrs={'class': 'form-select'}),
            'precio': forms.NumberInput(attrs={
                'step': '0.01',
                'min': '0',
                'placeholder': '0.00',
                'class': 'form-control',
            }),
            'imagen': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }
        labels = {
            'nombre': 'Nombre',
            'descripcion': 'Descripción',
            'marca': 'Marca',
            'precio': 'Precio',
            'imagen': 'Imagen',
        }
