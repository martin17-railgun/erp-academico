"""Pruebas reproducibles para los criterios TPS, MIS, DSS y excepciones."""
from datetime import date
from decimal import Decimal
from django.core.exceptions import ValidationError
from django.test import TestCase, override_settings
from .models import Bloque, Trabajador, Variedad, Insumo, Tratamiento, MovimientoInventario, Cosecha
from .services import registrar_tratamiento, registrar_entrada, registrar_cosecha
from .analytics import indicadores, comparar

@override_settings(MONGO_URI='')
class IntegracionERPTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.bloque = Bloque.objects.create(codigo='B01',nombre='Norte',superficie_ha=Decimal('1.2'))
        cls.trabajador = Trabajador.objects.create(codigo='T01',nombre='Ana',tarifa_tallo=Decimal('0.03'))
        cls.variedad = Variedad.objects.create(nombre='Freedom')
        cls.a = Insumo.objects.create(codigo='A',nombre='Fungicida Alfa',stock=Decimal('20'),stock_minimo=Decimal('5'),costo_unitario=Decimal('10'))
        cls.b = Insumo.objects.create(codigo='B',nombre='Fungicida Beta',stock=Decimal('4'),stock_minimo=Decimal('2'),costo_unitario=Decimal('8'))

    def datos(self,cantidad):
        return {'fecha':date(2026,12,3),'bloque':self.bloque,'trabajador':self.trabajador,
                'insumo':self.a,'cantidad':Decimal(cantidad),'observacion':'Prueba'}

    def test_caso_valido_tps_actualiza_inventario_y_trazabilidad(self):
        t=registrar_tratamiento(self.datos('2.00'))
        self.a.refresh_from_db()
        self.assertEqual(self.a.stock,Decimal('18.00'))
        self.assertEqual(t.movimiento.stock_anterior, Decimal('20.00'))
        self.assertEqual(t.movimiento.stock_posterior, Decimal('18.00'))
        self.assertEqual(t.movimiento.tratamiento_id,t.pk)
        self.assertEqual(t.costo_total,Decimal('20.00'))

    def test_caso_excepcion_sin_stock_no_hay_cambios(self):
        with self.assertRaisesMessage(ValidationError,'Stock insuficiente'):
            registrar_tratamiento(self.datos('100.00'))
        self.a.refresh_from_db()
        self.assertEqual(self.a.stock,Decimal('20'))
        self.assertEqual(Tratamiento.objects.count(),0)
        self.assertEqual(MovimientoInventario.objects.count(),0)

    def test_entrada_inventario_incrementa_y_registra_movimiento(self):
        m=registrar_entrada({'insumo':self.a,'cantidad':Decimal('5.00'),'referencia':'Compra demo'})
        self.a.refresh_from_db()
        self.assertEqual(self.a.stock,Decimal('25.00'))
        self.assertEqual(m.tipo,'ENTRADA')
        self.assertIsNone(m.tratamiento_id)

    def test_mis_calcula_indicadores_en_periodo(self):
        registrar_tratamiento(self.datos('2.00'))
        registrar_cosecha({'fecha':date(2026,12,3),'bloque':self.bloque,'variedad':self.variedad,'trabajador':self.trabajador,'tallos':100})
        d=indicadores(date(2026,12,1),date(2026,12,31))
        self.assertEqual(d['consumo'], Decimal('2.00'))
        self.assertEqual(d['costo_insumos'], Decimal('20.00'))
        self.assertEqual(d['tallos'], 100)
        self.assertEqual(d['costo_mano_obra'], Decimal('3.00'))

    def test_dss_compara_y_simula_stock(self):
        d=comparar(self.a,self.b,Decimal('2'),Decimal('2'),3,Decimal('20'))
        self.assertEqual(d['base']['mejor']['codigo'],'A')  # B sólo tiene 4 L
        self.assertFalse(d['base']['alternativas'][1]['factible'])
        self.assertEqual(d['sensibilidad']['alternativas'][0]['cantidad'],Decimal('7.20'))

    def test_dss_sin_viables(self):
        d=comparar(self.a,self.b,Decimal('100'),Decimal('100'),3,Decimal('20'))
        self.assertIsNone(d['base']['mejor'])
        self.assertIsNone(d['sensibilidad']['mejor'])


@override_settings(MONGO_URI='')
class ProteccionAccesoTests(TestCase):
    def test_anonimo_no_puede_ver_inventario(self):
        response=self.client.get('/inventarios/')
        self.assertEqual(response.status_code,302)
        self.assertIn('/ingresar/',response.url)

    def test_anonimo_no_puede_crear_tratamientos(self):
        response=self.client.post('/produccion/tratamientos/nuevo/',data={})
        self.assertEqual(response.status_code,302)
        self.assertEqual(Tratamiento.objects.count(),0)
