from django.contrib import admin
from django.utils.html import format_html
from catalogo.models import Linea, Producto, Encargo


@admin.register(Linea)
class LineaAdmin(admin.ModelAdmin):
    list_display = ['nombre']
    search_fields = ['nombre']


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'linea', 'precio_chileno', 'stock',
                    'disponible', 'apto_celiaco', 'miniatura')
    list_filter = ('linea', 'apto_celiaco', 'disponible')
    search_fields = ('nombre',)
    readonly_fields = ('miniatura',)
    fields = ('linea', 'nombre', 'precio', 'cantidad_porciones', 'apto_celiaco',
              'stock', 'disponible', 'imagen', 'miniatura')

    @admin.display(description='Vista previa')
    def miniatura(self, obj):
        if obj.imagen:
            return format_html(
                '<img src="{}" style="height:80px; border-radius:4px;">',
                obj.imagen.url
            )
        return '-'

    @admin.display(description='Precio')
    def precio_chileno(self, obj):
        return obj.formato_chileno()


@admin.register(Encargo)
class EncargoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'usuario', 'producto', 'nombre_cliente', 'cantidad_unidades',
                    'fecha_retiro', 'total_chileno']
    list_filter = ['producto', 'fecha_retiro', 'usuario']
    search_fields = ['nombre_cliente', 'correo_cliente']

    @admin.display(description='Total')
    def total_chileno(self, obj):
        return obj.formato_chilenototal()
    
   