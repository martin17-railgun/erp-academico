"""Evidencia complementaria de persistencia y consultas MongoDB desde Django.

El flujo funcional sigue usando transacciones de SQLite; MongoDB contiene una
proyección verificable e indexada de tratamiento y movimiento. No afirmar
atomicidad entre ambos motores.
"""
import logging
from django.conf import settings
from .models import Tratamiento

logger = logging.getLogger(__name__)


def coleccion():
    if not settings.MONGO_URI:
        return None
    from pymongo import MongoClient
    cliente = MongoClient(settings.MONGO_URI, serverSelectionTimeoutMS=3000, connectTimeoutMS=3000)
    cliente.admin.command('ping')
    return cliente[settings.MONGO_DB]['flujo_tratamientos']


def documento_tratamiento(pk):
    t = Tratamiento.objects.select_related('bloque', 'trabajador', 'insumo', 'movimiento').get(pk=pk)
    m = t.movimiento
    return {
        '_id': str(t.pk), 'tratamiento_id': t.pk, 'fecha': t.fecha.isoformat(),
        'bloque': {'id': t.bloque_id, 'codigo': t.bloque.codigo, 'nombre': t.bloque.nombre},
        'trabajador': {'id': t.trabajador_id, 'codigo': t.trabajador.codigo},
        'insumo': {'id': t.insumo_id, 'codigo': t.insumo.codigo, 'nombre': t.insumo.nombre, 'unidad': t.insumo.unidad},
        'registrado_por': (t.registrado_por.username if t.registrado_por_id else None),
        'cantidad': float(t.cantidad), 'costo_unitario': float(t.costo_unitario_aplicado),
        'costo_total': float(t.costo_total),
        'movimiento': {
            'id': m.pk, 'tipo': m.tipo, 'cantidad': float(m.cantidad),
            'stock_anterior': float(m.stock_anterior), 'stock_posterior': float(m.stock_posterior),
            'origen_tratamiento_id': t.pk,
        },
    }


def publicar_tratamiento_mongo(pk):
    if not settings.MONGO_URI:
        return False
    try:
        c = coleccion()
        c.replace_one({'_id': str(pk)}, documento_tratamiento(pk), upsert=True)
        return True
    except Exception:
        logger.exception('MongoDB no pudo reflejar tratamiento %s; SQLite conserva el registro.', pk)
        return False


def consultar_mongo(limit=12):
    """Lee desde MongoDB (find) los movimientos registrados por Django."""
    if not settings.MONGO_URI:
        return {'estado': 'No configurado', 'registros': [], 'total': 0}
    try:
        c = coleccion()
        docs = list(c.find({}, {'_id': 1, 'fecha': 1, 'bloque.codigo': 1, 'insumo.nombre': 1, 'cantidad': 1, 'movimiento.stock_posterior': 1}).sort('_id', -1).limit(limit))
        for doc in docs:
            doc['documento_id'] = doc.pop('_id', '')
        return {'estado': 'Conectado', 'registros': docs, 'total': c.count_documents({})}
    except Exception:
        logger.exception('No se pudo consultar MongoDB')
        return {'estado': 'Error de conexión', 'registros': [], 'total': 0}
