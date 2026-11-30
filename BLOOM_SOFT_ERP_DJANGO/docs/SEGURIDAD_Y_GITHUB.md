# Entrega segura en GitHub

Este proyecto pertenece al repositorio de trabajo `erp-académico`. Las instrucciones suponen que la rama predeterminada es `main` según la última configuración de Rulesets. Compruébalo en GitHub antes de publicar.

## Paso a paso

1. Descomprime el ZIP **fuera** de la carpeta `.git` que tengas, si existe.
2. En GitHub abre el repositorio y crea una **rama nueva** llamada `avance-erp-django` desde `main`.
3. Sube a esa rama las carpetas `bloom_soft`, `floricola`, `docs`, `assets`, y los archivos de la raíz.
4. Comprueba que el `README.md` esté en la raíz, no dentro de otra subcarpeta.
5. Asegúrate de que **NO** se suban `.env`, `db.sqlite3`, `.venv`, contraseñas ni URI de MongoDB.
6. Abre un **Pull Request** a `main`; espera la revisión exigida por el ruleset.
7. Tras integrar, verifica que el profesor puede acceder a las evidencias del README.

## Protección de rama

`PROTECCION_BLOOM_SOFT` debe apuntar a la rama predeterminada real (`main` o `principal`), bloquear `force push`, eliminar ramas y exigir pull request. La opción `Active` sola no prueba que todos los ajustes funcionen; comprobar las reglas aplicadas.

## Qué sí y qué no protege GitHub

- Las reglas limitan cambios en el **repositorio original**.
- No pueden evitar que terceros hagan cambios en su **propio fork público**.
- No hay forma de hacer un README público completamente ineditable por cualquiera que lo copie.
- Un repositorio privado ofrece control de lectura; si el docente necesita verlo, hay que darle acceso.

## Buenas prácticas de la aplicación

Django exige autenticación para acceder a pantallas y utiliza CSRF en formularios POST. Nunca usar `runserver` ni `DEBUG=True` como despliegue de producción pública. Las credenciales y secretos deben permanecer en un `.env` local no versionado.
