"""Cobertura para roles, accesos, auditoría y operación postcosecha."""
from datetime import date
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Bloque, Cosecha, Insumo, MovimientoInventario, Tratamiento, Trabajador, Variedad, ClasificacionCosecha
from .services import registrar_clasificacion


@override_settings(MONGO_URI='')
class PermisosYUsuariosTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('configurar_roles', verbosity=0)
        cls.bloque = Bloque.objects.create(codigo='B02', nombre='Sur', superficie_ha=Decimal('1.10'))
        cls.variedad = Variedad.objects.create(nombre='Freedom')
        cls.trabajador = Trabajador.objects.create(codigo='T02', nombre='Marta', tarifa_tallo=Decimal('0.03'))
        cls.insumo = Insumo.objects.create(
            codigo='F02', nombre='Fungicida prueba', categoria='FUNGICIDA',
            stock=Decimal('20.00'), stock_minimo=Decimal('5.00'), costo_unitario=Decimal('10.00'))
        cls.cosecha = Cosecha.objects.create(
            bloque=cls.bloque, variedad=cls.variedad, trabajador=cls.trabajador,
            tallos=100, fecha=date(2026, 12, 3), costo_mano_obra=Decimal('3.00'))
        User = get_user_model()
        cls.usuarios = {}
        for rol in ['Produccion', 'Postcosecha', 'Inventarios', 'Gerencia']:
            user = User.objects.create_user(username=rol.lower(), password='XyZ!1234567890-TEST')
            user.groups.add(Group.objects.get(name=rol))
            cls.usuarios[rol] = user
        cls.admin = User.objects.create_superuser('adminrol', 'admin@example.invalid', 'SuperSecret!12345')

    def usuario(self, rol):
        self.client.force_login(self.usuarios[rol])

    def test_permisos_creados_correctamente_e_idempotentes(self):
        call_command('configurar_roles', verbosity=0)
        u = get_user_model().objects.get(pk=self.usuarios['Produccion'].pk)
        self.assertTrue(u.has_perm('floricola.add_tratamiento'))
        self.assertFalse(u.has_perm('floricola.registrar_entrada'))
        self.assertFalse(u.is_staff)
        self.assertFalse(u.is_superuser)

    def test_produccion_puede_operar_pero_no_gerencia(self):
        self.usuario('Produccion')
        self.assertEqual(self.client.get(reverse('tratamientos')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nuevo_tratamiento')).status_code, 200)
        self.assertEqual(self.client.get(reverse('cosechas')).status_code, 200)
        self.assertEqual(self.client.get(reverse('mis')).status_code, 403)
        self.assertEqual(self.client.get(reverse('dss')).status_code, 403)
        self.assertEqual(self.client.get(reverse('inventario')).status_code, 403)

    def test_denegacion_post_no_modifica_stock(self):
        self.usuario('Inventarios')
        payload = {'fecha': '2026-12-03', 'bloque': self.bloque.pk,
                   'trabajador': self.trabajador.pk, 'insumo': self.insumo.pk,
                   'cantidad': '2.00', 'observacion': 'No permitido'}
        self.assertEqual(self.client.post(reverse('nuevo_tratamiento'), payload).status_code, 403)
        self.insumo.refresh_from_db()
        self.assertEqual(self.insumo.stock, Decimal('20.00'))
        self.assertEqual(Tratamiento.objects.count(), 0)
        self.assertEqual(MovimientoInventario.objects.count(), 0)

    def test_tratamiento_permitido_registra_responsable_y_movimiento(self):
        self.usuario('Produccion')
        payload = {'fecha': '2026-12-03', 'bloque': self.bloque.pk,
                   'trabajador': self.trabajador.pk, 'insumo': self.insumo.pk,
                   'cantidad': '2.00', 'observacion': 'Permitido'}
        resp = self.client.post(reverse('nuevo_tratamiento'), payload)
        self.assertEqual(resp.status_code, 302)
        t = Tratamiento.objects.get()
        self.insumo.refresh_from_db()
        self.assertEqual(self.insumo.stock, Decimal('18.00'))
        self.assertEqual(t.registrado_por, self.usuarios['Produccion'])
        self.assertEqual(t.movimiento.registrado_por, self.usuarios['Produccion'])

    def test_inventarios_puede_ingresar_sin_ver_mis(self):
        self.usuario('Inventarios')
        self.assertEqual(self.client.get(reverse('inventario')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_entrada')).status_code, 200)
        resp = self.client.post(reverse('nueva_entrada'), {
            'insumo': self.insumo.pk, 'cantidad': '5.00', 'referencia': 'Factura prueba'})
        self.assertEqual(resp.status_code, 302)
        m = MovimientoInventario.objects.get()
        self.assertEqual(m.registrado_por, self.usuarios['Inventarios'])
        self.assertEqual(m.stock_posterior, Decimal('25.00'))
        self.assertEqual(self.client.get(reverse('mis')).status_code, 403)
        self.assertEqual(self.client.get(reverse('nueva_cosecha')).status_code, 403)

    def test_gerencia_solo_lectura_y_acceso_a_mis_dss(self):
        self.usuario('Gerencia')
        self.assertEqual(self.client.get(reverse('mis')).status_code, 200)
        self.assertEqual(self.client.get(reverse('dss')).status_code, 200)
        self.assertEqual(self.client.get(reverse('mongo')).status_code, 200)
        self.assertEqual(self.client.get(reverse('inventario')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_entrada')).status_code, 403)
        self.assertEqual(self.client.get(reverse('nueva_clasificacion')).status_code, 403)

    def test_postcosecha_clasifica_y_respeta_total(self):
        self.usuario('Postcosecha')
        self.assertEqual(self.client.get(reverse('clasificaciones')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_clasificacion')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_cosecha')).status_code, 403)
        respuesta = self.client.post(reverse('nueva_clasificacion'), {
            'cosecha': self.cosecha.pk, 'categoria': 'EXPORTACION', 'cantidad': 75,
            'observacion': 'Exportación'})
        self.assertEqual(respuesta.status_code, 302)
        registro = ClasificacionCosecha.objects.get()
        self.assertEqual(registro.registrado_por, self.usuarios['Postcosecha'])
        with self.assertRaisesMessage(ValidationError, 'Clasificación excedida'):
            registrar_clasificacion({
                'cosecha': self.cosecha, 'categoria': 'NACIONAL', 'cantidad': 26,
                'observacion': ''}, usuario=self.usuarios['Postcosecha'])
        self.assertEqual(ClasificacionCosecha.objects.count(), 1)

    def test_administrador_acceso_total_y_no_autenticado_redirigido(self):
        resp = self.client.get(reverse('mis'))
        self.assertEqual(resp.status_code, 302)
        self.client.force_login(self.admin)
        self.assertEqual(self.client.get(reverse('mis')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_entrada')).status_code, 200)
        self.assertEqual(self.client.get(reverse('nueva_clasificacion')).status_code, 200)
        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 200)

    def test_menu_no_muestra_enlaces_no_autorizados(self):
        self.usuario('Postcosecha')
        response = self.client.get(reverse('inicio'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Postcosecha')
        self.assertNotContains(response, 'Panel gerencial · MIS')
        self.assertNotContains(response, 'MongoDB · Evidencias')
