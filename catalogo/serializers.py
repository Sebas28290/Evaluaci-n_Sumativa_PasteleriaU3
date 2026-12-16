from rest_framework import serializers
from .models import Linea, Producto, Encargo
from django.utils import timezone

class LineaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Linea
        fields = ['id', 'nombre']


class ProductoSerializer(serializers.ModelSerializer):
    linea = serializers.ReadOnlyField(source='linea.nombre')
    agotado = serializers.SerializerMethodField()
    imagen = serializers.SerializerMethodField()

    class Meta:
        model = Producto
        fields = ['id', 'linea', 'nombre', 'precio', 'cantidad_porciones',
                  'apto_celiaco', 'stock', 'agotado', 'imagen', 'disponible']
        read_only_fields = ['nombre', 'cantidad_porciones', 'apto_celiaco']

        def validate_stock(self, value):
            if value < 0:
                raise serializers.ValidationError('El stock no puede ser negativo.')
            return value
    
    def get_agotado(self, obj):
        return obj.stock <= 0

    def get_imagen(self, obj):
        if not obj.imagen:
            return None
        request = self.context.get('request')
        return request.build_absolute_uri(obj.imagen.url)


class EncargoSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.ReadOnlyField(source='producto.nombre')
    usuario = serializers.ReadOnlyField(source='usuario.username')

    class Meta:
        model = Encargo
        fields = ['id', 'codigo', 'usuario', 'producto', 'producto_nombre',
                  'nombre_cliente', 'correo_cliente', 'fecha_retiro',
                  'cantidad_unidades', 'fecha_hora_encargo']
        read_only_fields = ['codigo', 'nombre_cliente', 'correo_cliente',
                            'fecha_hora_encargo']
        
    def validate_cantidad_unidades(self, value):
        if value < 1 or value > 3:
            raise serializers.ValidationError('La cantidad debe estar entre 1 y 3.')
        return value

    def validate_fecha_retiro(self, value):
        if value < timezone.localdate():
            raise serializers.ValidationError('La fecha de retiro no puede ser anterior a hoy.')
        return value

    def validate(self, datos):
        producto = datos['producto']
        cantidad = datos['cantidad_unidades']
        if not producto.disponible:
            raise serializers.ValidationError('El producto no está disponible.')
        if producto.stock <= 0:
            raise serializers.ValidationError('El producto está agotado.')
        if cantidad > producto.stock:
            raise serializers.ValidationError('No hay stock suficiente.')
        return datos