# Usuarios, roles y permisos — BLOOM SOFT ECUADOR

> **Actualización segura para el proyecto Django existente.** No borra cosechas, tratamientos ni inventarios. No incluye usuarios con contraseñas conocidas. **No sustituye** los permisos de colaboradores de GitHub: estos roles se aplican dentro del ERP.

## Matriz de acceso

| Módulo / acción | Administrador* | Produccion | Postcosecha | Inventarios | Gerencia |
|---|:---:|:---:|:---:|:---:|:---:|
| Ver tratamientos | ✅ | ✅ | — | — | ✅ |
| Registrar tratamiento (descuenta stock) | ✅ | ✅ | — | — | — |
| Ver cosechas | ✅ | ✅ | ✅ | — | ✅ |
| Registrar cosecha | ✅ | ✅ | — | — | — |
| Ver clasificaciones | ✅ | — | ✅ | — | ✅ |
| Clasificar tallos | ✅ | — | ✅ | — | — |
| Ver inventario | ✅ | — | — | ✅ | ✅ |
| Registrar entrada de insumo | ✅ | — | — | ✅ | — |
| MIS | ✅ | — | — | — | ✅ |
| DSS | ✅ | — | — | — | ✅ |
| Evidencias de MongoDB | ✅ | — | — | — | ✅ |
| Administrar usuarios y grupos desde `/admin/` | ✅ | — | — | — | — |

*Administrador debe ser **superusuario** de Django. Pertenecer a un grupo llamado `Administrador` no concede ese nivel de acceso.

## Instalación en GitHub Codespaces

Abre la terminal en la carpeta correcta y usa el entorno virtual existente:

```bash
cd /workspaces/erp-academico/BLOOM_SOFT_ERP_DJANGO
source .venv/bin/activate
python manage.py check
python manage.py migrate
python manage.py configurar_roles
python manage.py test floricola
python manage.py runserver 0.0.0.0:8000
```

**Primero `migrate`, después `configurar_roles`.** La migración `0002_roles_y_clasificaciones.py` agrega columnas `registrado_por`, clasificación de tallos y permisos específicos. Las operaciones existentes permanecen; los registros antiguos tendrán `registrado_por = NULL` (visible como `Sistema`).

## Crear usuarios operativos sin contraseñas en el código

Ejecuta **uno por uno** en una terminal donde no esté corriendo `runserver`:

```bash
python manage.py crear_usuario_erp --usuario produccion01 --rol Produccion
python manage.py crear_usuario_erp --usuario postcosecha01 --rol Postcosecha
python manage.py crear_usuario_erp --usuario bodega01 --rol Inventarios
python manage.py crear_usuario_erp --usuario gerencia01 --rol Gerencia
```

Cada comando solicita una contraseña **en la terminal, sin mostrarla**. Evita usar una misma contraseña para todas las cuentas. No compartas ninguna en el README ni hagas capturas de las contraseñas.

Para el administrador, usa tu superusuario existente (`codespace`, si es el que creaste) o crea otro con:

```bash
python manage.py createsuperuser
```

**Nunca promociones usuarios comunes a `is_superuser=True` solo para poder mostrarles más pantallas.** Usa el grupo apropiado.

## Cómo administrar después de iniciar sesión

Abre el puerto privado 8000 del Codespace e inicia sesión como superusuario:

- `/admin/auth/user/`: crea, desactiva o gestiona cuentas.
- `/admin/auth/group/`: revisa la matriz de grupos.
- Para un usuario operativo nuevo: `is_active=True`, `is_staff=False`, `is_superuser=False`, y **un solo grupo de operación**.
- Para quitar acceso, desmarca `is_active` o elimina el grupo. No es necesario borrar la cuenta ni la auditoría histórica.

Si cambias una pertenencia a grupo, cierra sesión y vuelve a entrar para comprobar el menú y los permisos.

## Pruebas de permisos y trazabilidad

| Cuenta | Acción válida | Acción rechazada |
|---|---|---|
| Produccion | Registrar tratamiento: descuenta stock, crea movimiento y autor | Intentar abrir MIS → 403 |
| Postcosecha | Clasificar hasta la cantidad cosechada | Clasificar más tallos disponibles → error sin guardar |
| Inventarios | Registrar entrada: aumenta stock y guarda autor | Registrar tratamiento → 403 |
| Gerencia | Consultar MIS/DSS, inventario en solo lectura | Registrar entrada → 403 |
| Administrador | Todas las funciones y administración de cuentas | No aplica |

Verifica también que un usuario anónimo sea redirigido a `/ingresar/`.

## Evidencias para la rúbrica

Guarda capturas de: grupos creados, un usuario por rol (sin contraseñas), menú por rol, registro válido, usuario responsable en el movimiento, excepción 403, excepción sin tallos suficientes, tests y revisión de permisos.

**Nota:** La evidencia real de MongoDB requiere configurar la conexión por separado. Estos cambios no alteran la arquitectura de persistencia SQLite + proyección MongoDB; tampoco garantizan por sí solos el puntaje completo de MongoDB en la rúbrica.

## Seguridad de GitHub

- Los permisos internos de Django no determinan quién puede editar el repositorio.
- Para el profesor, un repositorio público es visible sin añadirlo como colaborador. Si se hace privado, debe tener acceso a GitHub por separado.
- Mantén `.env`, `db.sqlite3`, `.venv/` y contraseñas fuera de cualquier commit.
- Desarrolla en la rama `desarrollo-bloom-soft` y revisa los cambios con un Pull Request hacia `main`.

## Registro de usuarios vs. registro del equipo

Los usuarios de operación del ERP son ficticios; los tres integrantes reales deben seguir documentando su rol, tareas, aporte y evidencias en `docs/REGISTRO_EQUIPO.md` para cumplir la rúbrica.
