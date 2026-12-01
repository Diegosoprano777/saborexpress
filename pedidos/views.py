from django.http import HttpResponse
from rest_framework import viewsets
from rest_framework.response import Response
from .models import OrdenPedido
from .serializers import OrdenPedidoSerializer


def inicio(request):
    html = """
    <div style="font-family: Arial; text-align: center; padding: 50px;">
        <h1>🍽️ Sistema de Pedidos y Restaurante - SaborExpress_ADSO (Orquestado)</h1>
        <p>Backend Django + MySQL 8.4 + Docker Compose funcionando en red privada.</p>
        <p>
            <a href="/api/ordenes/">Consultar Órdenes en MySQL (JSON)</a> |
            <a href="/api/docs/">Swagger (CRUD)</a> |
            <a href="/admin/">Panel Administrativo Django</a>
        </p>
    </div>
    """
    return HttpResponse(html)


class OrdenPedidoViewSet(viewsets.ModelViewSet):
    """
    CRUD de órdenes:
    GET /api/ordenes/ · POST /api/ordenes/ · GET/PUT/PATCH/DELETE /api/ordenes/{id}/
    """
    queryset = OrdenPedido.objects.all()
    serializer_class = OrdenPedidoSerializer

    def list(self, request, *args, **kwargs):
        # Mismo formato de respuesta que /api/libros/ del Laboratorio 8
        ordenes = self.get_serializer(self.get_queryset(), many=True).data
        return Response({
            "motor_bd": "MySQL 8.4 Contenerizado",
            "total_registros": len(ordenes),
            "ordenes": ordenes,
        })
