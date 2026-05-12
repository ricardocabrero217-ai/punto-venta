from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('productos/agregar/', views.agregar_producto, name='agregar_producto'),
    path('productos/json/', views.lista_productos_json, name='productos_json'),
    path('productos/vender/<int:producto_id>/', views.vender_producto, name='vender_producto'),
]
