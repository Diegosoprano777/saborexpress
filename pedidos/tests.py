from decimal import Decimal
from django.test import TestCase
from rest_framework.test import APIClient
from .models import OrdenPedido


class OrdenPedidoTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_crear_orden_modelo(self):
        orden = OrdenPedido.objects.create(
            codigo_orden='ORD-UNIT-001',
            numero_mesa=2,
            mesero_responsable='Diego Alejandro',
            plato_principal='Ajiaco santafereño',
            bebida='Jugo de mora',
            subtotal=Decimal('32000.00'),
        )
        self.assertEqual(str(orden), 'ORD-UNIT-001 - Mesa 2 (En Preparación)')

    def test_api_crear_y_listar_ordenes(self):
        payload = {
            'codigo_orden': 'ORD-API-001',
            'numero_mesa': 5,
            'mesero_responsable': 'Josept Nicolas',
            'plato_principal': 'Bandeja paisa',
            'bebida': 'Limonada de coco',
            'observaciones_cocina': 'Sin chicharrón',
            'subtotal': '38000.00',
            'propina_incluida': True,
            'estado_orden': 'En Preparación',
        }
        post_resp = self.client.post('/api/ordenes/', payload, format='json')
        self.assertEqual(post_resp.status_code, 201)

        get_resp = self.client.get('/api/ordenes/')
        self.assertEqual(get_resp.status_code, 200)
        self.assertEqual(get_resp.data['total_registros'], 1)

    def test_api_rechaza_mesa_invalida(self):
        payload = {
            'codigo_orden': 'ORD-ERR-001',
            'numero_mesa': 0,
            'mesero_responsable': 'Diego Alejandro',
            'plato_principal': 'Sancocho',
            'bebida': 'Agua',
            'subtotal': '25000.00',
            'propina_incluida': True,
            'estado_orden': 'En Preparación',
        }
        resp = self.client.post('/api/ordenes/', payload, format='json')
        self.assertEqual(resp.status_code, 400)
