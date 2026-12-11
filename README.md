<div align="center">

<img src="BLOOM_SOFT_ERP_DJANGO/assets/BLOOM_BANNER.svg" alt="BLOOM SOFT ECUADOR · Sistema Integrado de Gestión Florícola" width="100%" />

<br/>

### 🌹 De la cosecha a la decisión: una florícola, un sistema conectado.

**Proyecto final · Fundamentos de Sistemas de Información · PUCE · 2026**

![Python](https://img.shields.io/badge/Python-3.10%2B-377758?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2_LTS-164834?style=flat-square&logo=django&logoColor=white)
![MongoDB](https://img.shields.io/badge/MongoDB_Atlas-Integraci%C3%B3n-3E8060?style=flat-square&logo=mongodb&logoColor=white)
![Estado](https://img.shields.io/badge/Estado-Prototipo_acad%C3%A9mico-B8758D?style=flat-square)
![GitHub](https://img.shields.io/badge/Entrega-GitHub_Codespaces-52617B?style=flat-square&logo=github)

[![Abrir en GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/martin17-railgun/erp-academico)

**[🚀 Ejecutar en Codespaces](#-guía-rápida-para-el-docente)** · **[👤 Acceso y roles](#-ingreso-y-usuarios-de-prueba)** · **[🧪 Probar el ERP](#-recorrido-de-evaluación-paso-a-paso)** · **[🍃 MongoDB](#-conexión-y-evidencias-de-mongodb-atlas)** · **[📁 Evidencias](#-documentación-y-evidencias)**

</div>

---

## ✦ Bienvenida al proyecto

**BLOOM SOFT ECUADOR** es un ERP académico desarrollado en **Django** para una empresa florícola ficticia dedicada a producir, clasificar y comercializar rosas. Integra **Producción**, **Postcosecha**, **Inventarios** y **Gerencia** mediante registros compartidos, reglas de negocio, trazabilidad y herramientas de análisis.

> **Para el docente:** esta página funciona como **manual de instalación, acceso, uso y evaluación**. No necesita instalar Visual Studio Code en su computadora: puede abrir un entorno GitHub Codespaces desde el navegador. El proyecto **no es un sitio publicado permanentemente**; debe iniciarse un servidor Django en un Codespace o ambiente equivalente.

<div align="center">

<img src="assets/vista_principal_codespaces.webp" alt="Captura real del panel principal de Bloom Soft en GitHub Codespaces" width="93%" />

<sub>Vista de referencia del prototipo ejecutándose en GitHub Codespaces. Los datos visibles son de demostración.</sub>

</div>

### ¿Qué puede evaluar?

| Área | Qué hacer | Qué se comprueba |
|---|---|---|
| **TPS / Producción** | Registrar tratamiento fitosanitario | Validación de stock y operación trazable |
| **Inventarios** | Revisar existencias y movimientos | Descuento automático ligado al tratamiento |
| **Postcosecha** | Clasificar tallos de una cosecha | No se permite clasificar más tallos que los cosechados |
| **MIS** | Consultar indicadores por fechas | Consumo y costo calculados a partir de transacciones |
| **DSS** | Comparar dos fungicidas y modificar dosis | Recomendación según costo y disponibilidad |
| **MongoDB** | Consultar documentos sincronizados | Lectura desde Atlas mediante PyMongo |
| **Seguridad** | Entrar con distintos roles | Accesos controlados en las vistas del servidor |

---

## 🚀 Guía rápida para el docente

### 1. Acceder al código

**Repositorio oficial:** [github.com/martin17-railgun/erp-academico](https://github.com/martin17-railgun/erp-academico)

El repositorio está configurado como **público**, por lo que el código se puede leer sin una invitación. Para ejecutar el proyecto con GitHub Codespaces es necesario iniciar sesión con una cuenta GitHub que tenga acceso a Codespaces.

1. Abra el enlace del repositorio.
2. Asegúrese de visualizar la **rama `main`** con la carpeta `BLOOM_SOFT_ERP_DJANGO` (una vez integrado el trabajo mediante Pull Request).
3. Pulse el botón verde **Code / Código → Codespaces → Create codespace on main**. GitHub también permite abrir un Codespace desde [codespaces.new/martin17-railgun/erp-academico](https://codespaces.new/martin17-railgun/erp-academico).
4. Espere a que el entorno muestre el **Explorador** y la **Terminal**.

> **Nota de acceso:** cada Codespace es un entorno independiente. Un Codespace del docente no comparte automáticamente los usuarios locales, la base SQLite ni los secretos personales del Codespace de los autores.

### 2. Preparar Django en la Terminal (Linux / Codespaces)

Copie y ejecute **el bloque completo**, ubicado desde la carpeta raíz del repositorio:

```bash
cd /workspaces/erp-academico/BLOOM_SOFT_ERP_DJANGO

python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Crear configuración local SIN versionarla.
cp -n .env.example .env

# Base de datos, permisos y catálogos ficticios.
python manage.py migrate
python manage.py configurar_roles
python manage.py cargar_demo

# Verificación de Django.
python manage.py check
```

**Resultado esperado de la última línea:** `System check identified no issues (0 silenced).`

> **Importante:** use esta configuración **solo para evaluación/desarrollo**, con el puerto de Codespaces en modo **Private**. No es un despliegue de producción. Configure un `DJANGO_SECRET_KEY` propio en `.env` y no lo publique en GitHub.

### 3. Crear una cuenta de acceso

Como la copia del docente comienza sin las cuentas locales del equipo, cree **su propio administrador de evaluación**:

```bash
python manage.py createsuperuser
```

Django solicitará el nombre de usuario, correo (opcional) y contraseña de forma interactiva. **El proyecto no trae contraseñas predeterminadas.**

Para probar cada rol, puede crear cuentas adicionales con estos comandos (uno por uno):

```bash
python manage.py crear_usuario_erp --usuario produccion01 --rol Produccion
python manage.py crear_usuario_erp --usuario postcosecha01 --rol Postcosecha
python manage.py crear_usuario_erp --usuario bodega01 --rol Inventarios
python manage.py crear_usuario_erp --usuario gerencia01 --rol Gerencia
```

Cada comando solicita una **contraseña nueva**. Las cuentas son locales de la instalación del evaluador; no requieren utilizar las credenciales privadas del equipo.

### 4. Iniciar el servidor y abrir la interfaz

```bash
python manage.py runserver 0.0.0.0:8000
```

1. Abra la pestaña inferior **Ports / Puertos** de Codespaces.
2. Identifique el puerto **8000**, con visibilidad **Private**.
3. Seleccione **Open in Browser / Abrir en el navegador**.
4. Ingrese a la ruta **`/ingresar/`** con su usuario creado en el paso anterior.

La dirección del puerto tiene habitualmente la estructura `https://NOMBRE-DEL-CODESPACE-8000.app.github.dev/`; **no es una URL permanente** y cambia según el entorno. No utilice `0.0.0.0:8000` como URL del navegador.

<details>
<summary><strong>🛠️ Ayuda: error DisallowedHost o CSRF 403 en Codespaces</strong></summary>

En `.env` ajuste los hosts permitidos a:

```dotenv
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost,.app.github.dev
```

Si el formulario muestra **«Falló la comprobación de origen»**, hay que autorizar el **origen HTTPS exacto** del Codespace, sin desactivar CSRF. En `BLOOM_SOFT_ERP_DJANGO/bloom_soft/settings.py` puede añadirse después de definir `ALLOWED_HOSTS`:

```python
# Autorizar de forma específica la URL reenviada por GitHub Codespaces.
codespace = os.getenv('CODESPACE_NAME')
if codespace:
    codespace_host = f'{codespace}-8000.app.github.dev'
    if codespace_host not in ALLOWED_HOSTS:
        ALLOWED_HOSTS.append(codespace_host)
    CSRF_TRUSTED_ORIGINS = [f'https://{codespace_host}']
```

Guarde el archivo, reinicie `runserver`, actualice el formulario y repita la operación. No elimine `CsrfViewMiddleware`, no utilice comodines amplios y no desactive TLS.

</details>

---

## 👤 Ingreso y usuarios de prueba

Los usuarios del ERP representan **funciones empresariales**; no se deben confundir con los colaboradores que administran el repositorio GitHub.

| Rol | Usuario de ejemplo | Acceso permitido |
|---|---|---|
| **Administrador** | El que cree con `createsuperuser` | Todos los módulos; usuarios y grupos en `/admin/` |
| **Producción** | `produccion01` | Cosechas y tratamientos, con registro del responsable |
| **Postcosecha** | `postcosecha01` | Consulta de cosechas y clasificación de tallos |
| **Inventarios** | `bodega01` | Existencias, movimientos y entradas de insumos |
| **Gerencia** | `gerencia01` | Consultas de inventario, MIS, DSS y evidencias MongoDB |

Para cambiar de rol, use **Salir** en la esquina superior derecha e ingrese con la otra cuenta. Un intento de acceder a una vista no autorizada produce una respuesta **403**; no basta con ocultar el botón del menú.

> Las contraseñas se entregan **solo mediante un canal privado o son creadas por el propio evaluador**. Nunca se escriben en este README ni en archivos versionados.

---

## 🧪 Recorrido de evaluación paso a paso

> **Datos de referencia de la carga inicial:** bloque `B01`, trabajador `T001`, insumo `FUN-A` (20 L a $10/L) e insumo `FUN-B` (15 L a $8/L). Si la base de datos ya contiene movimientos, las existencias finales serán distintas; compare **antes y después** de la misma operación.

### Prueba 1 · Transacción TPS válida y efecto entre módulos

1. Con **Administrador** o **Producción**, abra **Tratamientos**. Antes de registrar, consulte el stock de `FUN-A` desde una cuenta autorizada para **Inventarios** o **Gerencia**; inicialmente es **20 L** en una base de demostración nueva.
2. Pulse **Registrar tratamiento** y complete:

| Campo | Valor de prueba |
|---|---|
| Fecha | Fecha actual de la evaluación |
| Bloque | `B01 · Invernadero Norte` |
| Trabajador | `T001 · Ana Flores` |
| Insumo | `FUN-A · Fungicida Alfa` |
| Cantidad | `2.00` litros |
| Observación | `Aplicación preventiva de prueba` |

3. Presione **Guardar tratamiento**. Debe aparecer un mensaje de confirmación y un tratamiento identificado como `TR-<id>`.
4. Ingrese con **Administrador**, **Inventarios** o **Gerencia** a **Inventarios**. Compruebe que el stock de `FUN-A` cambió **20 → 18 L**, con una salida que conserva el origen del tratamiento y el usuario responsable.
5. El costo de esa aplicación es **2 × $10 = $20**.

**Qué demuestra:** dos áreas conectadas, actualización transaccional de existencias, regla de negocio y trazabilidad TPS → Inventarios.

### Prueba 2 · Caso de excepción obligatorio

1. Regrese a **Tratamientos → Registrar tratamiento**.
2. Seleccione el mismo insumo `FUN-A`, pero indique **100.00 L**, superiores al stock disponible.
3. Pulse **Guardar tratamiento**.
4. Compruebe el mensaje de **stock insuficiente**.
5. Revise el inventario: **el stock no debe cambiar** y **no deben existir un tratamiento ni una salida nuevos** por ese intento.

**Qué demuestra:** la operación inválida se rechaza sin afectar los datos.

### Prueba 3 · Operación propia de Inventarios

1. Ingrese con `bodega01` o una cuenta administrativa.
2. Abra **Inventarios → Registrar entrada**.
3. Seleccione `FUN-A`, ingrese **5.00 L** y la referencia `COMPRA-001`.
4. Guarde. El sistema debe sumar cinco litros al stock y generar un movimiento de **ENTRADA** con su responsable.

### Prueba 4 · Producción y Postcosecha

1. Con `produccion01`, abra **Cosechas → Nueva cosecha** y registre, por ejemplo, **100 tallos** del bloque `B01`, variedad `Freedom`, trabajador `T001`.
2. Cierre sesión e ingrese con `postcosecha01`.
3. Abra **Postcosecha → Clasificar tallos**; seleccione la cosecha creada y clasifique **75 tallos** para exportación.
4. Intente clasificar **26 tallos adicionales** de esa misma cosecha.
5. El sistema debe rechazar el intento porque solo quedan **25 tallos sin clasificar**.

**Qué demuestra:** información compartida entre cosecha y clasificación, con validación de cantidades.

### Prueba 5 · Panel gerencial MIS

1. Ingrese con `gerencia01` o Administrador.
2. Abra **Panel gerencial · MIS**.
3. Seleccione un período que incluya la fecha del tratamiento válido y consulte el reporte.
4. Compruebe los dos indicadores exigidos:

| Indicador | Fórmula | Pregunta gerencial |
|---|---|---|
| **Consumo de insumos** | Suma de cantidades de tratamientos del período | ¿Cuánto insumo se utilizó? |
| **Costo de insumos** | Suma de costos totales de tratamientos del período | ¿Cuánto costaron los tratamientos? |

Con solo el tratamiento válido de la primera prueba: **consumo = 2.00 L** y **costo = $20.00**. Si se registraron otros tratamientos en el período, aparecerán totales mayores.

### Prueba 6 · Apoyo a decisiones DSS

1. Para preparar el ejemplo con los catálogos iniciales, registre un tratamiento de **9.00 L de `FUN-B`**: el stock de `FUN-B` pasa de 15 a 6 L.
2. Ingrese con **Gerencia** y abra **Decisiones · DSS**.
3. Compare `FUN-A` y `FUN-B`, con **2.00 L por bloque**, **3 bloques** y **20 % de aumento de dosis**.
4. En el escenario base se requieren **6 L**: `FUN-A` cuesta **$60** y `FUN-B` cuesta **$48**; la alternativa más económica viable es **FUN-B**.
5. Al aumentar la dosis un **20 %**, se requieren **7.20 L**. `FUN-B` deja de ser viable porque solo tiene 6 L; `FUN-A` pasa a ser la opción recomendada si mantiene stock suficiente.

**Qué demuestra:** comparación de alternativas, disponibilidad como restricción y cambio justificado de recomendación al modificar un supuesto. El cálculo depende de los stocks actuales.

### Prueba 7 · Permisos por rol

| Cuenta | Acción autorizada | Intento que debe rechazarse |
|---|---|---|
| Producción | Crear tratamiento | Abrir MIS → **403** |
| Postcosecha | Clasificar cosecha | Abrir registro de tratamiento → **403** |
| Inventarios | Registrar entrada | Crear tratamiento → **403** |
| Gerencia | Consultar MIS/DSS | Registrar entrada → **403** |

Al iniciar sesión, el menú muestra solo las funciones disponibles para cada cuenta. La autorización también se comprueba en el servidor.

---

## 🍃 Conexión y evidencias de MongoDB Atlas

El proyecto tiene integración con **MongoDB Atlas y PyMongo**. En la ejecución comprobada por el equipo, Atlas respondió correctamente a la prueba `ping`; para obtener evidencias de documentos también es necesario registrar y sincronizar tratamientos.

### Arquitectura real de persistencia

```mermaid
flowchart LR
    A["🌹 Django · TPS"] --> B["SQLite · transacción principal"]
    B --> C["Tratamiento + movimiento de inventario"]
    C --> D["PyMongo · publicación posterior"]
    D --> E[("MongoDB Atlas · flujo_tratamientos")]
    E --> F["Página MongoDB · Evidencias"]
    classDef rosa fill:#F6E7EC,color:#833F58,stroke:#D8ACBB
    classDef verde fill:#DFF0E5,color:#1F583D,stroke:#88B299
    classDef oscuro fill:#214E40,color:#fff,stroke:#214E40
    class A rosa
    class B,C oscuro
    class D,E,F verde
```

**Alcance:** SQLite almacena la operación principal; MongoDB conserva una **proyección documental de consulta**. La escritura en MongoDB ocurre después de confirmar la transacción SQLite y puede requerir sincronización. **No constituye una transacción distribuida ni persistencia exclusivamente MongoDB.**

### Si el docente desea comprobar MongoDB en su propio Codespace

1. Solicite al equipo, por un **canal privado**, una credencial de Atlas autorizada para evaluación, o configure su propio clúster. **Las credenciales no se publican en GitHub**.
2. Asegure que Atlas permita la **IP pública de salida de su Codespace** (se puede consultar con `curl -4 -fsS https://api.ipify.org`).
3. En su GitHub personal, visite **Settings → Codespaces → Codespaces secrets → New secret**, cree `MONGO_URI` y autorice este repositorio. Para evaluar con una cuenta compartida, el equipo debe conceder el acceso adecuado previamente. También puede configurar `MONGO_URI` de forma local y privada en `.env`, sin versionarlo.
4. Detenga y vuelva a iniciar el Codespace para cargar el secreto.
5. Compruebe la conexión **sin imprimir credenciales**:

```bash
python -c "import os; print('MONGO_URI disponible:', bool(os.getenv('MONGO_URI')))"
python -c "import os; from pymongo import MongoClient; c=MongoClient(os.environ['MONGO_URI'],serverSelectionTimeoutMS=10000); c.admin.command('ping'); print('MongoDB Atlas: CONECTADO')"
```

6. Con un tratamiento válido ya registrado, sincronice desde la carpeta del proyecto:

```bash
python manage.py sincronizar_mongo
```

7. Inicie Django y abra **MongoDB · Evidencias** con **Administrador** o **Gerencia**; la pantalla consulta `bloom_soft_erp.flujo_tratamientos` y muestra tratamiento, bloque, insumo, cantidad y stock posterior.

> **Nota:** en un Codespace creado por otra persona, `MONGO_URI` puede no estar presente aunque el autor tenga la conexión funcionando, porque los **secretos de usuario no se transfieren entre cuentas**. Esto no impide evaluar el flujo TPS, MIS y DSS usando SQLite local. Para validar MongoDB en la entrega, adjuntar capturas reales de Atlas y de la consulta en la aplicación.

---

## 🧭 Mapa de navegación

| Sección | Ruta local dentro del servidor | Rol principal |
|---|---|---|
| Inicio de sesión | `/ingresar/` | Todos |
| Panel principal | `/` | Todos los autenticados |
| Tratamientos | `/produccion/tratamientos/` | Producción / Gerencia (consulta) |
| Registrar tratamiento | `/produccion/tratamientos/nuevo/` | Producción |
| Cosechas | `/produccion/cosechas/` | Producción / Postcosecha / Gerencia |
| Registrar cosecha | `/produccion/cosechas/nueva/` | Producción |
| Postcosecha | `/produccion/clasificaciones/` | Postcosecha / Gerencia |
| Clasificar cosecha | `/produccion/clasificaciones/nueva/` | Postcosecha |
| Inventarios | `/inventarios/` | Inventarios / Gerencia |
| Registrar entrada | `/inventarios/entrada/` | Inventarios |
| Panel MIS | `/gerencia/mis/` | Gerencia |
| Decisiones DSS | `/gerencia/dss/` | Gerencia |
| Evidencias MongoDB | `/evidencias/mongodb/` | Gerencia |
| Administración Django | `/admin/` | Superusuario |

El Administrador superusuario tiene permisos sobre todos los módulos.

---

## 📚 Documentación y evidencias

| Documento o evidencia | Abrir desde GitHub |
|---|---|
| **Análisis y justificación del ERP** | [docs/ANALISIS_ERP.md](BLOOM_SOFT_ERP_DJANGO/docs/ANALISIS_ERP.md) |
| **BPMN AS-IS (editable)** | [docs/BPMN_AS_IS.bpmn](BLOOM_SOFT_ERP_DJANGO/docs/BPMN_AS_IS.bpmn) |
| **BPMN TO-BE (editable)** | [docs/BPMN_TO_BE.bpmn](BLOOM_SOFT_ERP_DJANGO/docs/BPMN_TO_BE.bpmn) |
| **Vista previa BPMN AS-IS** | [Ver diagrama](BLOOM_SOFT_ERP_DJANGO/docs/BPMN_AS_IS.webp) |
| **Vista previa BPMN TO-BE** | [Ver diagrama](BLOOM_SOFT_ERP_DJANGO/docs/BPMN_TO_BE.webp) |
| **Modelo de datos y relaciones** | [docs/MODELO_DATOS.md](BLOOM_SOFT_ERP_DJANGO/docs/MODELO_DATOS.md) |
| **Guía de pruebas y sustentación** | [docs/PRUEBAS_Y_SUSTENTACION.md](BLOOM_SOFT_ERP_DJANGO/docs/PRUEBAS_Y_SUSTENTACION.md) |
| **Estado de evidencias para la entrega** | [docs/EVIDENCIAS_ENTREGA.md](BLOOM_SOFT_ERP_DJANGO/docs/EVIDENCIAS_ENTREGA.md) |
| **Roles y permisos** | [docs/GUIA_USUARIOS_Y_PERMISOS.md](BLOOM_SOFT_ERP_DJANGO/docs/GUIA_USUARIOS_Y_PERMISOS.md) |
| **Registro de aportes del equipo** | [docs/REGISTRO_EQUIPO.md](BLOOM_SOFT_ERP_DJANGO/docs/REGISTRO_EQUIPO.md) |
| **Seguridad y entrega GitHub** | [docs/SEGURIDAD_Y_GITHUB.md](BLOOM_SOFT_ERP_DJANGO/docs/SEGURIDAD_Y_GITHUB.md) |
| **Código fuente Django** | [BLOOM_SOFT_ERP_DJANGO/](BLOOM_SOFT_ERP_DJANGO/) |

**Vista previa del proceso propuesto:**

<div align="center">
<img src="BLOOM_SOFT_ERP_DJANGO/docs/BPMN_TO_BE.webp" alt="BPMN TO-BE del proceso integrado de la florícola" width="95%" />
</div>

### Registro de integrantes

| Integrante | Participación |
|---|---|
| **Martin Villavicencio** | Administración del repositorio e integración |
| **Matías Aguilera** | Integrante del equipo de desarrollo |
| **Daniel Pillajo** | Integrante del equipo de desarrollo |

Los **roles definitivos, tareas realizadas y enlaces a commits o Pull Requests** deben completarse con evidencias verificables en [`REGISTRO_EQUIPO.md`](BLOOM_SOFT_ERP_DJANGO/docs/REGISTRO_EQUIPO.md). Los roles operativos del ERP no sustituyen este registro académico.

---

## 📸 Capturas que faltan adjuntar

La guía del profesor exige **demostrar** un caso válido, una excepción, el efecto entre módulos y el uso de los registros en MIS y DSS. El código y los manuales están versionados, pero **todavía no hay capturas de esas operaciones** bajo `docs/evidencias/` en este repositorio.

**Antes de la entrega:** generar las capturas reales indicadas en [EVIDENCIAS_ENTREGA.md](BLOOM_SOFT_ERP_DJANGO/docs/EVIDENCIAS_ENTREGA.md), agregarlas al repositorio y enlazarlas en el README. No reemplazar capturas de una ejecución real con ejemplos inventados.

---

## ✅ Verificación técnica y reproducibilidad

Para ejecutar la batería automatizada desde la carpeta `BLOOM_SOFT_ERP_DJANGO`:

```bash
python manage.py check
python manage.py test floricola -v 2
```

Los tests incluyen operaciones válidas, rechazos por stock, cálculos MIS/DSS y controles de permisos. **El resultado real debe registrarse con una captura de terminal; este README no declara que se hayan ejecutado con éxito en el Codespace del docente.**

### Solución rápida de inconvenientes

| Mensaje | Qué revisar |
|---|---|
| `No module named bloom_soft` | Ejecutar comandos dentro de `BLOOM_SOFT_ERP_DJANGO` y comprobar la carpeta `bloom_soft/` |
| `That port is already in use` | El puerto 8000 ya tiene otro servidor; reutilizarlo o detener el proceso anterior |
| `DisallowedHost` | Añadir el host de Codespaces a `DJANGO_ALLOWED_HOSTS` |
| `CSRF verification failed (403)` | Autorizar el origen HTTPS exacto de Codespaces en `CSRF_TRUSTED_ORIGINS` |
| `PermissionDenied (403)` | Ingresar con un rol que tenga permiso sobre la acción |
| `MONGO_URI disponible: False` | Crear el secreto para el repositorio y reiniciar el Codespace |
| `SSL handshake failed` al acceder a Atlas | Comprobar la IP pública **actual** del Codespace y su autorización en Atlas |
| `No configurado` en la página MongoDB | No se ha establecido `MONGO_URI` para ese entorno |
| MongoDB `0 / N` | Es posible que haya tratamientos en SQLite aún sin sincronizar; ejecutar `sincronizar_mongo` |

---

## 🔐 Seguridad y condiciones de evaluación

> **Aviso de seguridad (10/12/2026):** se retiraron contraseñas que habían quedado publicadas en una versión anterior de este README. Los valores expuestos deben **cambiarse** en Django y en cualquier cuenta donde se reutilizaron. Eliminar una línea no borra su presencia en el historial de commits; no reutilizar esas credenciales. Entregar accesos de evaluación en privado o pedir al docente que cree sus propias cuentas desde el README.


- **No se versionan** `.env`, `db.sqlite3`, `.venv/`, contraseñas, tokens ni cadenas de conexión a Atlas.
- El proyecto utiliza autenticación de Django y protección CSRF en formularios.
- La rama `main` del repositorio original está prevista como **rama protegida**. Los cambios de trabajo se desarrollan en `desarrollo-bloom-soft` y se incorporan mediante **Pull Request**.
- El servidor de desarrollo de Codespaces debe mantenerse en **Private**. Para acceso externo directo se requiere un despliegue diseñado y protegido para ese fin; **el enlace al repositorio no es automáticamente el enlace a una aplicación en ejecución**.
- No se necesita dar permisos de escritura sobre el repositorio únicamente para **leer el código**. Si la visibilidad cambiase a privada, el equipo gestionará el acceso del docente por GitHub.

---

<div align="center">

### 🌹 BLOOM SOFT ECUADOR

**Cultivamos innovación. Conectamos procesos. Transformamos datos en decisiones.**

<sub>Pontificia Universidad Católica del Ecuador · Ingeniería en Sistemas de Información · Fundamentos de Sistemas de Información · 2026</sub>

</div>
