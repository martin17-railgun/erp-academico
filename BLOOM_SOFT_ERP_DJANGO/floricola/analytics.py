"""MIS y DSS construidos a partir de datos REALES del modelo del ERP."""
from datetime import date
from decimal import Decimal
from django.db.models import Sum, Count
from .models import Tratamiento, Cosecha, Insumo
from .services import dinero


def indicadores(inicio, fin):
    tratamiento = Tratamiento.objects.filter(fecha__range=(inicio, fin))
    totales = tratamiento.aggregate(cantidad=Sum('cantidad'), costo=Sum('costo_total'), operaciones=Count('id'))
    cosechas = Cosecha.objects.filter(fecha__range=(inicio, fin)).aggregate(tallos=Sum('tallos'), costo=Sum('costo_mano_obra'))
    por_insumo = list(tratamiento.values('insumo__nombre', 'insumo__unidad').annotate(cantidad=Sum('cantidad'), costo=Sum('costo_total')).order_by('-costo'))
    return {
        'inicio': inicio, 'fin': fin,
        'consumo': totales['cantidad'] or Decimal('0.00'),
        'costo_insumos': totales['costo'] or Decimal('0.00'),
        'operaciones': totales['operaciones'],
        'tallos': cosechas['tallos'] or 0,
        'costo_mano_obra': cosechas['costo'] or Decimal('0.00'),
        'por_insumo': por_insumo,
        'max_cantidad_insumo': max((x['cantidad'] for x in por_insumo), default=Decimal('1.00')) or Decimal('1.00'),
        'max_costo_insumo': max((x['costo'] for x in por_insumo), default=Decimal('1.00')) or Decimal('1.00'),
    }


def comparar(a, b, dosis_a, dosis_b, bloques, aumento=Decimal('20.00')):
    """Escenario base y sensibilidad; se descartan alternativas con stock insuficiente.

    Para cada insumo: cantidad=dosis_por_bloque*bloques*(1+aumento/100).
    Costo=cantidad*costo_unitario. Recomendación menor costo entre factibles.
    """
    def evaluar(pct):
        resultados = []
        for insumo, dosis in [(a,dosis_a), (b,dosis_b)]:
            cantidad = (Decimal(dosis) * Decimal(bloques) * (Decimal('1') + Decimal(pct)/Decimal('100'))).quantize(Decimal('0.01'))
            costo = dinero(cantidad * insumo.costo_unitario)
            resultados.append({
                'codigo': insumo.codigo, 'nombre': insumo.nombre, 'cantidad': cantidad,
                'costo': costo, 'stock': insumo.stock, 'unidad': insumo.unidad,
                'factible': insumo.stock >= cantidad,
            })
        viables = [x for x in resultados if x['factible']]
        mejor = min(viables, key=lambda x:(x['costo'], x['codigo'])) if viables else None
        return {'alternativas': resultados, 'mejor': mejor, 'porcentaje': pct, 'max_costo': max((x['costo'] for x in resultados), default=Decimal('1.00')) or Decimal('1.00')}
    return {'base': evaluar(Decimal('0')), 'sensibilidad': evaluar(Decimal(aumento)),
            'bloques': bloques, 'aumento': aumento}
