from rest_framework import serializers
from .models import Linea, Producto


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

    def get_agotado(self, obj):
        return obj.stock <= 0

    def get_imagen(self, obj):
        if not obj.imagen:
            return None
        request = self.context.get('request')
        return request.build_absolute_uri(obj.imagen.url)