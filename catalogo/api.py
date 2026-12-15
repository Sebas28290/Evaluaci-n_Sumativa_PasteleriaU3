from rest_framework import viewsets, permissions, mixins
from catalogo.models import Linea, Producto, Encargo
from catalogo.serializers import LineaSerializer, ProductoSerializer, EncargoSerializer


class LineaViewSet(viewsets.ReadOnlyModelViewSet):

    queryset = Linea.objects.all()
    serializer_class = LineaSerializer
    permission_classes = [permissions.AllowAny]


class ProductoViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = ProductoSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        productos = Producto.objects.filter(disponible=True).order_by('id')
        linea = self.request.query_params.get('linea')
        buscar = self.request.query_params.get('buscar')
        if linea:
            productos = productos.filter(linea_id=linea)
        if buscar:
            productos = productos.filter(nombre__icontains=buscar)
        return productos


class EncargoViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.CreateModelMixin, viewsets.GenericViewSet):

    serializer_class = EncargoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Encargo.objects.filter(usuario=self.request.user).order_by('-fecha_hora_encargo')

    def perform_create(self, serializer):
        usuario = self.request.user
        encargo = serializer.save(
            usuario=usuario,
            nombre_cliente=usuario.first_name or usuario.username,
            correo_cliente=usuario.email,
        )
        producto = encargo.producto
        producto.stock = producto.stock - encargo.cantidad_unidades
        producto.save()