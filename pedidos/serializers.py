from rest_framework import serializers
from .models import OrdenPedido


class OrdenPedidoSerializer(serializers.ModelSerializer):
    class Meta:
        model = OrdenPedido
        fields = [
            'id', 'codigo_orden', 'numero_mesa', 'mesero_responsable',
            'plato_principal', 'bebida', 'observaciones_cocina',
            'subtotal', 'propina_incluida', 'estado_orden',
        ]

    def validate_numero_mesa(self, value):
        if value <= 0:
            raise serializers.ValidationError('El número de mesa debe ser mayor que 0.')
        return value

    def validate_subtotal(self, value):
        if value < 0:
            raise serializers.ValidationError('El subtotal no puede ser negativo.')
        return value
