# PARCHE — Roles y permisos de Bloom Soft Ecuador

Este paquete se aplica **sobre el proyecto ya existente** en GitHub Codespaces.

**Archivos que este paquete NO incluye** (se preservan): `.env`, `.venv/`, `db.sqlite3`, `bloom_soft/settings.py`, `README.md` principal, y los BPMN previos.

## Aplicar el parche

1. Subir este ZIP a la carpeta raíz `/workspaces/erp-academico` del Codespace.
2. Descomprimir el ZIP con el nombre exacto (en el comando cambia el nombre si hay `(2)`, etc.).
3. Abrir otra terminal distinta de la que usa `runserver`, o detener Django con Ctrl+C.
4. Dentro de `BLOOM_SOFT_ERP_DJANGO` ejecutar:

```bash
python manage.py check
python manage.py migrate
python manage.py configurar_roles
python manage.py test floricola
```

5. Crear cuentas mediante `crear_usuario_erp`. Ver `docs/GUIA_USUARIOS_Y_PERMISOS.md`.
6. Iniciar Django y probar cinco roles.
7. Revisar `git status --short`, eliminar el ZIP antes de versionar y hacer commit solo de archivos de código seguros.

**Advertencia:** el ZIP reemplaza las versiones anteriores de vistas, modelos y plantillas (no tu `.env`). Si tú modificaste esas mismas vistas desde la versión original, compara tus cambios antes de extraer (`git diff` o copia de seguridad). La migración no elimina registros existentes.

**Pruebas:** archivos revisados con compilación de Python; la suite Django debe ejecutarse en Codespaces porque este entorno de empaquetado no dispone de Django instalado.
