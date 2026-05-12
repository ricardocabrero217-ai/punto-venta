# Punto de Venta — Abarrotes
### Universidad Bancaria de México | Programación en la Nube | ISC1101-V

Sistema web de punto de venta desarrollado con **Django (Python)**.

---

## Funcionalidades

- Login con usuario y contraseña (acceso restringido)
- Registro de productos con imagen
- Consulta de productos en tabla actualizable
- Venta con modal de confirmación
- Panel de administración en `/admin/`

---

## Requisitos

- Python 3.10 o superior
- pip

---

## Instalación paso a paso

### 1. Clonar / descomprimir el proyecto

```bash
# Si descargaste el ZIP:
unzip punto_venta.zip
cd punto_venta
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear la base de datos

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Cargar datos iniciales (marcas, productos y usuario admin)

```bash
python setup_inicial.py
```

Esto crea:
- Marcas: Coca-Cola, Sabritas, Gamesa, Jarritos, Bimbo
- 4 productos de ejemplo
- Usuario: **admin** / Contraseña: **admin123**

### 6. Ejecutar el servidor

```bash
python manage.py runserver
```

Abre en tu navegador: **http://127.0.0.1:8000**

---

## Credenciales

| Campo | Valor |
|-------|-------|
| Usuario | `admin` |
| Contraseña | `admin123` |
| Panel Admin | `http://127.0.0.1:8000/admin/` |

---

## Estructura del proyecto

```
punto_venta/
├── manage.py
├── requirements.txt
├── setup_inicial.py
├── db.sqlite3              ← se crea al hacer migrate
├── media/                  ← imágenes subidas
│   └── productos/
├── static/
├── punto_venta/            ← configuración Django
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── tienda/                 ← app principal
    ├── models.py           ← Marca, Producto, Venta, DetalleVenta
    ├── views.py            ← Login, index, agregar, vender
    ├── forms.py
    ├── urls.py
    ├── admin.py
    └── templates/
        └── tienda/
            ├── login.html
            └── index.html
```

---

## Guía de GitHub — 3 ramas requeridas

### Configuración inicial

```bash
# Inicializar repositorio
git init
git add .
git commit -m "init: estructura inicial del proyecto"

# Conectar con GitHub (cambia la URL por la tuya)
git remote add origin https://github.com/TU_USUARIO/punto-venta.git
git push -u origin main
```

### Rama Development

```bash
git checkout -b development

# Aquí haces todos tus commits de desarrollo, por ejemplo:
git add tienda/models.py
git commit -m "feat: agrega modelos Producto, Marca, Venta y DetalleVenta"

git add tienda/views.py
git commit -m "feat: implementa vistas login, index y vender_producto"

git add tienda/templates/
git commit -m "feat: agrega templates login e index con Bootstrap"

git push origin development
```

### Rama QA

```bash
git checkout -b qa

# Aquí documentas observaciones/bugs encontrados:
git commit --allow-empty -m "qa: prueba login con credenciales incorrectas — pasa"
git commit --allow-empty -m "qa: prueba registro de producto sin imagen — pasa"
git commit --allow-empty -m "qa: prueba modal de venta — pasa"
git commit --allow-empty -m "qa: prueba actualización automática de tabla — pasa"

git push origin qa
```

### Subir proyecto terminado a Main

```bash
git checkout main
git merge development
git push origin main
```

---

## Diagrama Entidad-Relación

```
USUARIOS ||--o{ VENTAS : realiza
MARCAS   ||--o{ PRODUCTOS : tiene
PRODUCTOS ||--o{ DETALLE_VENTA : contiene
VENTAS   ||--|{ DETALLE_VENTA : incluye

USUARIOS      { id, username, password, nombre, created_at }
MARCAS        { id, nombre }
PRODUCTOS     { id, marca_id, nombre, descripcion, precio, imagen, created_at }
VENTAS        { id, usuario_id, total, fecha }
DETALLE_VENTA { id, venta_id, producto_id, cantidad, precio_unitario }
```

---

## Entregables

1. **Liga del repositorio GitHub** (copia y pega la URL al entregar)
2. **Archivo ZIP** con el proyecto y la base de datos:

```bash
# Comprimir el proyecto
zip -r punto_venta_TUNOMBRE.zip punto_venta/
```
