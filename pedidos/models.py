from django.db import models


class OrdenPedido(models.Model):
    """Tabla principal de SaborExpress_ADSO (9 campos)."""

    ESTADO_EN_PREPARACION = 'En Preparación'
    ESTADO_ENTREGADO = 'Entregado'
    ESTADO_PAGADO = 'Pagado'
    ESTADOS = [
        (ESTADO_EN_PREPARACION, 'En Preparación'),
        (ESTADO_ENTREGADO, 'Entregado'),
        (ESTADO_PAGADO, 'Pagado'),
    ]

    codigo_orden = models.CharField(max_length=20, unique=True)
    numero_mesa = models.IntegerField()
    mesero_responsable = models.CharField(max_length=100)
    plato_principal = models.CharField(max_length=150)
    bebida = models.CharField(max_length=100)
    observaciones_cocina = models.TextField(blank=True)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    propina_incluida = models.BooleanField(default=True)
    estado_orden = models.CharField(max_length=20, choices=ESTADOS, default=ESTADO_EN_PREPARACION)

    class Meta:
        verbose_name = 'Orden de Pedido'
        verbose_name_plural = 'Órdenes de Pedido'
        ordering = ['id']

    def __str__(self):
        return f"{self.codigo_orden} - Mesa {self.numero_mesa} ({self.estado_orden})"
