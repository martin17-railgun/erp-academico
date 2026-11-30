"""Pantallas del ERP, navegación, TPS, MIS y DSS."""
from datetime import date
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db.models import Sum
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from django.utils import timezone

from .models import Insumo, Bloque, Tratamiento, Cosecha, MovimientoInventario, ClasificacionCosecha
from .forms import TratamientoForm, CosechaForm, PeriodoForm, EscenarioForm, EntradaForm, ClasificacionForm
from .services import registrar_tratamiento, registrar_cosecha, registrar_entrada, registrar_clasificacion
from .analytics import indicadores, comparar
from .mongo_sync import consultar_mongo


@login_required
def inicio(request):
    """Pantalla adaptada a permisos, sin mostrar métricas sensibles a otros roles."""
    hoy = timezone.localdate()
    mes = hoy.replace(day=1)
    puede_mis = request.user.has_perm('floricola.consultar_mis')
    puede_tratamientos = request.user.has_perm('floricola.view_tratamiento')
    puede_stock = request.user.has_perm('floricola.view_insumo')
    return render(request, 'floricola/inicio.html', {
        'pagina': 'inicio',
        'puede_mis': puede_mis,
        'puede_tratamientos': puede_tratamientos,
        'puede_stock': puede_stock,
        'resumen': indicadores(mes, hoy) if puede_mis else None,
        'ultimos': (Tratamiento.objects.select_related('bloque', 'insumo').all()[:6]
                    if puede_tratamientos else []),
        'alertas': (Insumo.objects.filter(activo=True).order_by('stock')[:8]
                    if puede_stock else []),
        'bloques': Bloque.objects.count() if puede_mis else None,
    })


@login_required
@permission_required('floricola.add_tratamiento', raise_exception=True)
@require_http_methods(['GET','POST'])
def crear_tratamiento(request):
    form = TratamientoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        try:
            t = registrar_tratamiento(form.cleaned_data, usuario=request.user)
            messages.success(request, f'Tratamiento TR-{t.pk} registrado. Se descontó el insumo y se creó el movimiento de inventario.')
            return redirect('tratamientos')
        except ValidationError as e:
            form.add_error(None, e)
    return render(request, 'floricola/formulario.html', {
        'pagina':'tratamientos', 'form':form, 'titulo':'Registrar tratamiento',
        'subtitulo':'La aplicación descuenta el insumo y registra su origen en inventario.',
        'accion':'Guardar tratamiento', 'volver':'tratamientos', 'icono':'🌱',
    })


@login_required
@permission_required('floricola.view_tratamiento', raise_exception=True)
def tratamientos(request):
    return render(request, 'floricola/tratamientos.html', {
        'pagina':'tratamientos',
        'tratamientos':Tratamiento.objects.select_related('bloque','trabajador','insumo','movimiento').all()[:80]
    })


@login_required
@permission_required('floricola.add_cosecha', raise_exception=True)
@require_http_methods(['GET','POST'])
def crear_cosecha(request):
    form = CosechaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        try:
            t = registrar_cosecha(form.cleaned_data, usuario=request.user)
            messages.success(request, f'Cosecha CO-{t.pk} registrada. Mano de obra calculada: ${t.costo_mano_obra}.')
            return redirect('cosechas')
        except ValidationError as e:
            form.add_error(None,e)
    return render(request, 'floricola/formulario.html', {
        'pagina':'cosechas','form':form, 'titulo':'Registrar cosecha',
        'subtitulo':'El costo a destajo se calcula usando la tarifa del trabajador.',
        'accion':'Guardar cosecha','volver':'cosechas','icono':'🌹'
    })


@login_required
@permission_required('floricola.view_cosecha', raise_exception=True)
def cosechas(request):
    return render(request, 'floricola/cosechas.html', {
        'pagina':'cosechas',
        'cosechas':Cosecha.objects.select_related('bloque','variedad','trabajador').all()[:80],
    })


@login_required
@permission_required('floricola.view_insumo', raise_exception=True)
def inventario(request):
    return render(request, 'floricola/inventario.html', {
        'pagina':'inventario',
        'insumos':Insumo.objects.all(),
        'movimientos':MovimientoInventario.objects.select_related('insumo','tratamiento').all()[:80],
    })


@login_required
@permission_required('floricola.registrar_entrada', raise_exception=True)
@require_http_methods(['GET','POST'])
def crear_entrada(request):
    form = EntradaForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        try:
            movimiento=registrar_entrada(form.cleaned_data, usuario=request.user)
            messages.success(request, f'Entrada INV-{movimiento.pk} registrada. Nuevo stock: {movimiento.stock_posterior}.')
            return redirect('inventario')
        except ValidationError as e:
            form.add_error(None,e)
    return render(request, 'floricola/formulario.html', {
        'pagina':'inventario','form':form, 'titulo':'Registrar entrada de insumo',
        'subtitulo':'Se incrementará el stock y quedará registrado el movimiento de entrada.',
        'accion':'Guardar entrada', 'volver':'inventario','icono':'📦'
    })


@login_required
@permission_required('floricola.consultar_mis', raise_exception=True)
def mis(request):
    form = PeriodoForm(request.GET or None)
    datos = indicadores(form.cleaned_data['inicio'], form.cleaned_data['fin']) if form.is_valid() else None
    return render(request, 'floricola/mis.html', {'pagina':'mis','form':form,'datos':datos})


@login_required
@permission_required('floricola.consultar_dss', raise_exception=True)
def dss(request):
    form = EscenarioForm(request.GET or None)
    resultado = None
    if form.is_valid():
        d = form.cleaned_data
        resultado = comparar(d['alternativa_a'], d['alternativa_b'], d['dosis_a'], d['dosis_b'], d['bloques'], d['aumento'])
    return render(request, 'floricola/dss.html', {'pagina':'dss','form':form,'resultado':resultado})


@login_required
@permission_required('floricola.consultar_evidencias_mongo', raise_exception=True)
def mongodb_evidencias(request):
    return render(request, 'floricola/mongodb.html', {
        'pagina':'mongo', 'mongo':consultar_mongo(),
        'sqlite':Tratamiento.objects.count(),
    })


@login_required
@permission_required('floricola.view_clasificacioncosecha', raise_exception=True)
def clasificaciones(request):
    return render(request, 'floricola/clasificaciones.html', {
        'pagina': 'clasificaciones',
        'clasificaciones': ClasificacionCosecha.objects.select_related(
            'cosecha', 'cosecha__bloque', 'registrado_por').all()[:80],
    })


@login_required
@permission_required('floricola.add_clasificacioncosecha', raise_exception=True)
@require_http_methods(['GET', 'POST'])
def crear_clasificacion(request):
    form = ClasificacionForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        try:
            obj = registrar_clasificacion(form.cleaned_data, usuario=request.user)
            messages.success(request, f'Clasificación CL-{obj.pk} registrada y vinculada a la cosecha CO-{obj.cosecha_id}.')
            return redirect('clasificaciones')
        except ValidationError as exc:
            form.add_error(None, exc)
    return render(request, 'floricola/formulario.html', {
        'pagina': 'clasificaciones', 'form': form, 'titulo': 'Clasificar tallos',
        'subtitulo': 'La cantidad clasificada nunca puede superar los tallos de la cosecha.',
        'accion': 'Guardar clasificación', 'volver': 'clasificaciones', 'icono': '🌸',
    })
