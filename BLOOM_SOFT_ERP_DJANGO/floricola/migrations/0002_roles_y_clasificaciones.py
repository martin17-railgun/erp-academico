from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
from django.core.validators import MinValueValidator


class Migration(migrations.Migration):
    dependencies = [
        ('floricola', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterModelOptions(
            name='insumo',
            options={
                'ordering': ['codigo'],
                'permissions': [
                    ('consultar_mis', 'Consultar los indicadores gerenciales MIS'),
                    ('consultar_dss', 'Consultar el analizador de decisiones DSS'),
                    ('consultar_evidencias_mongo', 'Consultar evidencias de MongoDB'),
                ],
            },
        ),
        migrations.AlterModelOptions(
            name='movimientoinventario',
            options={
                'ordering': ['-creado_en', '-id'],
                'permissions': [('registrar_entrada', 'Registrar una entrada de inventario')],
            },
        ),
        migrations.AddField(
            model_name='tratamiento',
            name='registrado_por',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='%(class)s_registros', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='cosecha',
            name='registrado_por',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='%(class)s_registros', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='movimientoinventario',
            name='registrado_por',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='movimientos_registrados', to=settings.AUTH_USER_MODEL),
        ),
        migrations.CreateModel(
            name='ClasificacionCosecha',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('categoria', models.CharField(choices=[('EXPORTACION','Exportación'),('NACIONAL','Mercado nacional'),('DESCARTE','Descarte')], max_length=15)),
                ('cantidad', models.PositiveIntegerField(validators=[MinValueValidator(1)])),
                ('observacion', models.CharField(blank=True, max_length=240)),
                ('registrado_en', models.DateTimeField(auto_now_add=True)),
                ('cosecha', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='clasificaciones', to='floricola.cosecha')),
                ('registrado_por', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='clasificaciones_registradas', to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-registrado_en','-id']},
        ),
    ]
