"""Matriz central de autorización. Cada capacidad se valida en las vistas del servidor."""

# Nombres legibles utilizados en la administración y pruebas.
ROLES = {
    'Produccion': [
        'view_bloque', 'view_variedad', 'view_trabajador',
        'view_tratamiento', 'add_tratamiento',
        'view_cosecha', 'add_cosecha',
    ],
    'Postcosecha': [
        'view_bloque', 'view_variedad', 'view_trabajador',
        'view_cosecha', 'view_clasificacioncosecha', 'add_clasificacioncosecha',
    ],
    'Inventarios': [
        'view_insumo', 'view_movimientoinventario', 'registrar_entrada',
    ],
    'Gerencia': [
        'view_bloque', 'view_variedad', 'view_trabajador',
        'view_insumo', 'view_movimientoinventario',
        'view_tratamiento', 'view_cosecha', 'view_clasificacioncosecha',
        'consultar_mis', 'consultar_dss', 'consultar_evidencias_mongo',
    ],
    # Administrador: cuenta superuser creada con createsuperuser.
    # Pertenecer al grupo Administrador NO eleva privilegios por sí solo.
    'Administrador': [],
}

# Cuentas comunes: se crean sin is_staff ni is_superuser.
ROLES_OPERATIVOS = tuple(k for k in ROLES if k != 'Administrador')
