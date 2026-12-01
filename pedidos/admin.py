from django.contrib import admin
from .models import OrdenPedido


@admin.register(OrdenPedido)
class OrdenPedidoAdmin(admin.ModelAdmin):
    list_display = ('codigo_orden', 'numero_mesa', 'mesero_responsable', 'plato_principal',
                    'subtotal', 'propina_incluida', 'estado_orden')
    list_filter = ('estado_orden', 'propina_incluida')
    search_fields = ('codigo_orden', 'mesero_responsable', 'plato_principal')
