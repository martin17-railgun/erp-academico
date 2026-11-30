# Migración inicial del esquema. Generada para Django 5.2.
import django.db.models.deletion
import django.core.validators
from decimal import Decimal
from django.db import migrations, models
import django.utils.timezone

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Bloque',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('codigo',models.CharField(max_length=12,unique=True)),
            ('nombre',models.CharField(max_length=80)),
            ('superficie_ha',models.DecimalField(decimal_places=2,max_digits=8,validators=[django.core.validators.MinValueValidator(Decimal('0.01'))])),
        ],options={'ordering':['codigo'],'verbose_name':'Bloque de cultivo','verbose_name_plural':'Bloques de cultivo'}),
        migrations.CreateModel(name='Variedad',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('nombre',models.CharField(max_length=80,unique=True)),
        ],options={'ordering':['nombre']}),
        migrations.CreateModel(name='Trabajador',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('codigo',models.CharField(max_length=12,unique=True)),
            ('nombre',models.CharField(max_length=100)),
            ('tarifa_tallo',models.DecimalField(decimal_places=4,default=Decimal('0.0300'),max_digits=9,validators=[django.core.validators.MinValueValidator(0)])),
        ],options={'ordering':['nombre']}),
        migrations.CreateModel(name='Insumo',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('codigo',models.CharField(max_length=12,unique=True)),
            ('nombre',models.CharField(max_length=100)),
            ('categoria',models.CharField(choices=[('FUNGICIDA','Fungicida'),('FERTILIZANTE','Fertilizante'),('OTRO','Otro')],default='FUNGICIDA',max_length=15)),
            ('unidad',models.CharField(default='L',max_length=20)),
            ('stock',models.DecimalField(decimal_places=2,max_digits=12,validators=[django.core.validators.MinValueValidator(0)])),
            ('stock_minimo',models.DecimalField(decimal_places=2,default=Decimal('5.00'),max_digits=12,validators=[django.core.validators.MinValueValidator(0)])),
            ('costo_unitario',models.DecimalField(decimal_places=2,max_digits=12,validators=[django.core.validators.MinValueValidator(0)])),
            ('activo',models.BooleanField(default=True)),
        ],options={'ordering':['codigo']}),
        migrations.CreateModel(name='Cosecha',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('tallos',models.PositiveIntegerField(validators=[django.core.validators.MinValueValidator(1)])),
            ('fecha',models.DateField(default=django.utils.timezone.localdate)),
            ('costo_mano_obra',models.DecimalField(decimal_places=2,max_digits=12)),
            ('registrado_en',models.DateTimeField(auto_now_add=True)),
            ('bloque',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='cosechas',to='floricola.bloque')),
            ('trabajador',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='floricola.trabajador')),
            ('variedad',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='floricola.variedad')),
        ],options={'ordering':['-fecha','-id']}),
        migrations.CreateModel(name='Tratamiento',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('cantidad',models.DecimalField(decimal_places=2,max_digits=12,validators=[django.core.validators.MinValueValidator(Decimal('0.01'))])),
            ('fecha',models.DateField(default=django.utils.timezone.localdate)),
            ('costo_unitario_aplicado',models.DecimalField(decimal_places=2,max_digits=12)),
            ('costo_total',models.DecimalField(decimal_places=2,max_digits=14)),
            ('observacion',models.CharField(blank=True,max_length=240)),
            ('registrado_en',models.DateTimeField(auto_now_add=True)),
            ('bloque',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='tratamientos',to='floricola.bloque')),
            ('insumo',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='tratamientos',to='floricola.insumo')),
            ('trabajador',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to='floricola.trabajador')),
        ],options={'ordering':['-fecha','-id']}),
        migrations.CreateModel(name='MovimientoInventario',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('tipo',models.CharField(choices=[('ENTRADA','Entrada'),('SALIDA','Salida')],default='SALIDA',max_length=10)),
            ('referencia',models.CharField(blank=True,max_length=150)),
            ('cantidad',models.DecimalField(decimal_places=2,max_digits=12)),
            ('stock_anterior',models.DecimalField(decimal_places=2,max_digits=12)),
            ('stock_posterior',models.DecimalField(decimal_places=2,max_digits=12)),
            ('creado_en',models.DateTimeField(auto_now_add=True)),
            ('insumo',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='movimientos',to='floricola.insumo')),
            ('tratamiento',models.OneToOneField(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,related_name='movimiento',to='floricola.tratamiento')),
        ],options={'ordering':['-creado_en','-id']}),
    ]
