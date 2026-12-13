from rest_framework import viewsets, permissions
from .models import Linea, Producto
from .serializers import LineaSerializer, ProductoSerializer


class LineaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Linea.objects.all()
    serializer_class = LineaSerializer
    permission_classes = [permissions.AllowAny]


class ProductoViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ProductoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return Producto.objects.filter(disponible=True).order_by('id')