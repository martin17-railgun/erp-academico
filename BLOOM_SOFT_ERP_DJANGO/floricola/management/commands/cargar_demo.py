"""Datos ficticios de ejemplo; idempotente, sin contraseñas predefinidas."""
from decimal import Decimal
from django.core.management.base import BaseCommand
from floricola.models import Bloque, Trabajador, Variedad, Insumo

class Command(BaseCommand):
    help='Carga catálogos ficticios de prueba para Bloom Soft Ecuador.'

    def handle(self, *args, **kwargs):
        for codigo,nombre,area in [('B01','Invernadero Norte','1.50'),('B02','Invernadero Sur','1.20'),('B03','Bloque Experimental','0.80')]:
            Bloque.objects.get_or_create(codigo=codigo,defaults={'nombre':nombre,'superficie_ha':Decimal(area)})
        for nombre in ['Freedom','Explorer','Mondial']:
            Variedad.objects.get_or_create(nombre=nombre)
        for codigo,nombre,tarifa in [('T001','Ana Flores','0.0300'),('T002','Luis Vera','0.0350'),('T003','Marta Ruiz','0.0320')]:
            Trabajador.objects.get_or_create(codigo=codigo,defaults={'nombre':nombre,'tarifa_tallo':Decimal(tarifa)})
        for codigo,nombre,categoria,stock,costo,unidad in [
            ('FUN-A','Fungicida Alfa','FUNGICIDA','20.00','10.00','L'),
            ('FUN-B','Fungicida Beta','FUNGICIDA','15.00','8.00','L'),
            ('FER-A','Fertilizante Foliar','FERTILIZANTE','35.00','5.00','L'),
            ('OTR-A','Insumo Biológico','OTRO','12.00','7.00','L'),
        ]:
            Insumo.objects.get_or_create(codigo=codigo,defaults={
                'nombre':nombre,'categoria':categoria,'stock':Decimal(stock),
                'stock_minimo':Decimal('5.00'),'costo_unitario':Decimal(costo),'unidad':unidad,
            })
        self.stdout.write(self.style.SUCCESS('Catálogos de ejemplo cargados. No se alteraron los datos existentes.'))
