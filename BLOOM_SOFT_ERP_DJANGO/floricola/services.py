"""Lógica TPS: reglas de negocio, atomicidad y trazabilidad cruzada."""
from decimal import Decimal, ROUND_HALF_UP
from django.core.exceptions import ValidationError
from django.db import transaction
from .models import Insumo, Tratamiento, MovimientoInventario, Cosecha, Trabajador

CENT = Decimal('0.01')


def dinero(n):
    return Decimal(n).quantize(CENT, rounding=ROUND_HALF_UP)


def registrar_tratamiento(datos, usuario=None):
    """Crea tratamiento + salida de inventario en una sola transacción SQL.

    Reglas: cantidad positiva, insumo activo, stock suficiente.
    La relación OneToOne conserva el origen del movimiento.
    """
    cantidad = datos['cantidad']
    if cantidad <= 0:
        raise ValidationError('La cantidad debe ser mayor a cero.')
    with transaction.atomic():
        # select_for_update bloquea la fila en PostgreSQL; SQLite serializa escrituras.
        insumo = Insumo.objects.select_for_update().get(pk=datos['insumo'].pk)
        if not insumo.activo:
            raise ValidationError('El insumo está inactivo.')
        if insumo.stock < cantidad:
            raise ValidationError(
                f'Stock insuficiente de {insumo.nombre}: disponible {insumo.stock} {insumo.unidad}; solicitado {cantidad} {insumo.unidad}.'
            )
        anterior = insumo.stock
        posterior = anterior - cantidad
        costo = dinero(cantidad * insumo.costo_unitario)
        t = Tratamiento.objects.create(
            fecha=datos['fecha'], bloque=datos['bloque'], trabajador=datos['trabajador'],
            insumo=insumo, cantidad=cantidad, costo_unitario_aplicado=insumo.costo_unitario,
            costo_total=costo, observacion=datos.get('observacion', ''),
            registrado_por=usuario,
        )
        insumo.stock = posterior
        insumo.save(update_fields=['stock'])
        MovimientoInventario.objects.create(
            tratamiento=t, insumo=insumo, tipo='SALIDA', cantidad=cantidad,
            stock_anterior=anterior, stock_posterior=posterior, registrado_por=usuario,
        )
        # Si existe URI de MongoDB, copia el documento después del COMMIT SQL.
        # Requiere conectividad MongoDB; no equivale a una transacción distribuida.
        from .mongo_sync import publicar_tratamiento_mongo
        transaction.on_commit(lambda pk=t.pk: publicar_tratamiento_mongo(pk))
        return t


def registrar_cosecha(datos, usuario=None):
    tallos = datos['tallos']
    if tallos <= 0:
        raise ValidationError('Los tallos deben ser positivos.')
    with transaction.atomic():
        trabajador = Trabajador.objects.get(pk=datos['trabajador'].pk)
        cosecha = Cosecha.objects.create(
            fecha=datos['fecha'], bloque=datos['bloque'], variedad=datos['variedad'],
            trabajador=trabajador, tallos=tallos, costo_mano_obra=dinero(tallos * trabajador.tarifa_tallo),
            registrado_por=usuario,
        )
        return cosecha


def registrar_entrada(datos, usuario=None):
    """Operación propia del módulo de inventarios; no modifica producción."""
    if datos['cantidad'] <= 0:
        raise ValidationError('La cantidad de ingreso debe ser positiva.')
    with transaction.atomic():
        insumo = Insumo.objects.select_for_update().get(pk=datos['insumo'].pk)
        if not insumo.activo:
            raise ValidationError('El insumo está inactivo.')
        previo = insumo.stock
        insumo.stock = previo + datos['cantidad']
        insumo.save(update_fields=['stock'])
        return MovimientoInventario.objects.create(
            tratamiento=None, insumo=insumo, tipo='ENTRADA', cantidad=datos['cantidad'],
            stock_anterior=previo, stock_posterior=insumo.stock, referencia=datos['referencia'],
            registrado_por=usuario,
        )


def registrar_clasificacion(datos, usuario=None):
    """Clasifica tallos de una cosecha sin exceder los tallos cosechados."""
    from django.db.models import Sum
    from .models import ClasificacionCosecha, Cosecha
    cantidad = datos['cantidad']
    if cantidad <= 0:
        raise ValidationError('La cantidad debe ser mayor a cero.')
    with transaction.atomic():
        cosecha = Cosecha.objects.select_for_update().get(pk=datos['cosecha'].pk)
        usados = (ClasificacionCosecha.objects.filter(cosecha=cosecha)
                  .aggregate(total=Sum('cantidad'))['total'] or 0)
        disponibles = cosecha.tallos - usados
        if cantidad > disponibles:
            raise ValidationError(
                f'Clasificación excedida: hay {disponibles} tallos sin clasificar y se solicitaron {cantidad}.'
            )
        return ClasificacionCosecha.objects.create(
            cosecha=cosecha, categoria=datos['categoria'], cantidad=cantidad,
            observacion=datos.get('observacion', ''), registrado_por=usuario,
        )
