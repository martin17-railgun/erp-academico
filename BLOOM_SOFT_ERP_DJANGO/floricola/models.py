"""Entidades y claves del ERP: bloque, variedad, trabajador, insumo y transacciones."""
from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator
from django.utils import timezone
from decimal import Decimal

MIN_POSITIVO = MinValueValidator(Decimal('0.01'))

class Bloque(models.Model):
    codigo = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=80)
    superficie_ha = models.DecimalField(max_digits=8, decimal_places=2, validators=[MIN_POSITIVO])

    class Meta:
        ordering = ['codigo']
        verbose_name = 'Bloque de cultivo'
        verbose_name_plural = 'Bloques de cultivo'

    def __str__(self):
        return f'{self.codigo} · {self.nombre}'

class Variedad(models.Model):
    nombre = models.CharField(max_length=80, unique=True)

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return self.nombre

class Trabajador(models.Model):
    codigo = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    tarifa_tallo = models.DecimalField(max_digits=9, decimal_places=4, default=Decimal('0.0300'), validators=[MinValueValidator(0)])

    class Meta:
        ordering = ['nombre']

    def __str__(self):
        return f'{self.codigo} · {self.nombre}'

class Insumo(models.Model):
    CATEGORIAS = [('FUNGICIDA', 'Fungicida'), ('FERTILIZANTE', 'Fertilizante'), ('OTRO', 'Otro')]
    codigo = models.CharField(max_length=12, unique=True)
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=15, choices=CATEGORIAS, default='FUNGICIDA')
    unidad = models.CharField(max_length=20, default='L')
    stock = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    stock_minimo = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal('5.00'), validators=[MinValueValidator(0)])
    costo_unitario = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(0)])
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ['codigo']
        permissions = [
            ('consultar_mis', 'Consultar los indicadores gerenciales MIS'),
            ('consultar_dss', 'Consultar el analizador de decisiones DSS'),
            ('consultar_evidencias_mongo', 'Consultar evidencias de MongoDB'),
        ]

    def __str__(self):
        return f'{self.codigo} · {self.nombre}'

    @property
    def stock_bajo(self):
        return self.stock <= self.stock_minimo

class Cosecha(models.Model):
    bloque = models.ForeignKey(Bloque, on_delete=models.PROTECT, related_name='cosechas')
    variedad = models.ForeignKey(Variedad, on_delete=models.PROTECT)
    trabajador = models.ForeignKey(Trabajador, on_delete=models.PROTECT)
    tallos = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    fecha = models.DateField(default=timezone.localdate)
    costo_mano_obra = models.DecimalField(max_digits=12, decimal_places=2)
    registrado_en = models.DateTimeField(auto_now_add=True)
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='%(class)s_registros')

    class Meta:
        ordering = ['-fecha', '-id']

    # Una cosecha puede clasificarse en varias categorías, sin superar el total de tallos.
    def __str__(self):
        return f'CO-{self.pk} · {self.bloque.codigo} · {self.tallos} tallos'


class ClasificacionCosecha(models.Model):
    """Clasificación de tallos de una cosecha; mantiene trazabilidad por usuario."""
    CATEGORIAS = [
        ('EXPORTACION', 'Exportación'),
        ('NACIONAL', 'Mercado nacional'),
        ('DESCARTE', 'Descarte'),
    ]
    cosecha = models.ForeignKey(Cosecha, on_delete=models.PROTECT, related_name='clasificaciones')
    categoria = models.CharField(max_length=15, choices=CATEGORIAS)
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    observacion = models.CharField(max_length=240, blank=True)
    registrado_en = models.DateTimeField(auto_now_add=True)
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='clasificaciones_registradas')

    class Meta:
        ordering = ['-registrado_en', '-id']

    def __str__(self):
        return f'CL-{self.pk} · {self.cosecha_id} · {self.get_categoria_display()}'


class Tratamiento(models.Model):
    """TPS en producción: uso de insumos ligado a un movimiento de inventario."""
    bloque = models.ForeignKey(Bloque, on_delete=models.PROTECT, related_name='tratamientos')
    trabajador = models.ForeignKey(Trabajador, on_delete=models.PROTECT)
    insumo = models.ForeignKey(Insumo, on_delete=models.PROTECT, related_name='tratamientos')
    cantidad = models.DecimalField(max_digits=12, decimal_places=2, validators=[MIN_POSITIVO])
    fecha = models.DateField(default=timezone.localdate)
    costo_unitario_aplicado = models.DecimalField(max_digits=12, decimal_places=2)
    costo_total = models.DecimalField(max_digits=14, decimal_places=2)
    observacion = models.CharField(max_length=240, blank=True)
    registrado_en = models.DateTimeField(auto_now_add=True)
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='%(class)s_registros')

    class Meta:
        ordering = ['-fecha', '-id']

    def __str__(self):
        return f'TR-{self.pk} · {self.bloque.codigo}'

class MovimientoInventario(models.Model):
    """El OneToOne garantiza trazabilidad 1 tratamiento -> 1 salida."""
    tratamiento = models.OneToOneField(Tratamiento, on_delete=models.PROTECT, related_name='movimiento', null=True, blank=True)
    insumo = models.ForeignKey(Insumo, on_delete=models.PROTECT, related_name='movimientos')
    tipo = models.CharField(max_length=10, choices=[('ENTRADA','Entrada'),('SALIDA','Salida')], default='SALIDA')
    referencia = models.CharField(max_length=150, blank=True)
    cantidad = models.DecimalField(max_digits=12, decimal_places=2)
    stock_anterior = models.DecimalField(max_digits=12, decimal_places=2)
    stock_posterior = models.DecimalField(max_digits=12, decimal_places=2)
    creado_en = models.DateTimeField(auto_now_add=True)
    registrado_por = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='movimientos_registrados')

    class Meta:
        ordering = ['-creado_en', '-id']
        permissions = [('registrar_entrada', 'Registrar una entrada de inventario')] 
