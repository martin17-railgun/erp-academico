<div align="center">

<img src="assets/BLOOM_BANNER.svg" alt="Bloom Soft Ecuador - Sistema ERP Florícola" width="100%"/>

<br/>

### Una florícola. Tres áreas. Un sistema conectado.

**Prototipo académico de gestión de producción, inventarios y análisis gerencial desarrollado con Django.**

<img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-265D49?style=flat-square"/>
<img alt="Django" src="https://img.shields.io/badge/Django-5.2_LTS-174B38?style=flat-square"/>
<img alt="SQLite" src="https://img.shields.io/badge/SQLite-Operativo-647D71?style=flat-square"/>
<img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-Opcional-55946C?style=flat-square"/>
<img alt="Estado" src="https://img.shields.io/badge/Estado-Prototipo_para_probar-D08B9C?style=flat-square"/>

[**Comenzar**](#-instalación-y-ejecución) · [**Módulos**](#-módulos) · [**BPMN**](#-modelado-de-procesos-y-datos) · [**Pruebas**](#-casos-de-prueba) · [**Equipo**](#-equipo)

</div>

---

## ✦ La idea

**BLOOM SOFT ECUADOR** es una empresa florícola ficticia que produce, clasifica y comercializa rosas. El ERP propuesto permite integrar actividades que antes podían gestionarse de forma manual: producción, tratamientos, entradas y salidas de inventario, costos e indicadores.

> **Nuestro caso demostrable:** registrar un tratamiento en Producción → comprobar el stock → generar una salida automática en Inventarios → conservar el ID del tratamiento → visualizar su costo en MIS y utilizar el stock actualizado en DSS.

![Ilustración de rosas](floricola/static/floricola/img/hero-roses.svg)

## 🌱 Módulos

| Área | Operaciones que incluye | Datos compartidos |
|---|---|---|
| **Producción** | Registrar cosechas por bloque/variedad/trabajador y tratamientos de insumos | Bloque, trabajador, insumo, cantidad, costo |
| **Inventarios** | Consultar stock, registrar entradas, listar salidas automáticas y rastrear el origen | Insumo, movimiento, tratamiento origen, stock anterior/posterior |
| **Administración / MIS** | Indicadores por período: consumo total y costo de insumos; datos adicionales de cosecha | Tratamientos, costos y fechas |
| **Gerencia / DSS** | Comparar dos fungicidas por costo y disponibilidad y simular variación de dosis | Stock y precios actuales del inventario |

## 🔗 Flujo TPS integrado

```mermaid
flowchart LR
    A[Registrar tratamiento] --> B{¿Stock suficiente?}
    B -->|No| C[Mostrar error y no guardar]
    B -->|Sí| D[Guardar tratamiento]
    D --> E[Descontar insumo]
    E --> F[Crear salida trazable]
    F --> G[Calcular MIS y DSS]
    classDef primary fill:#1D4D3E,color:#FFFFFF,stroke:#1D4D3E
    classDef neutral fill:#F5E9EB,color:#843F5E,stroke:#D3ABB8
    classDef warn fill:#FBEBD9,color:#855D2B,stroke:#DEBE8C
    class A,D,E,F,G primary
    class B neutral
    class C warn
```

**Reglas TPS:** cantidades positivas, insumo activo, existencias suficientes, transacción SQL atómica para tratamiento/salida, movimiento vinculado al registro que lo originó.

## 📊 MIS y DSS

**MIS — Indicador 1:** `Σ cantidad de tratamientos del período` (¿cuántas unidades se aplicaron?).  
**MIS — Indicador 2:** `Σ costo_total de tratamientos del período` (¿cuánto costaron?).  
Los indicadores tienen fechas inicial y final seleccionables. Los insumos de demostración usan litros.

**DSS:** para cada alternativa, calcula `cantidad = dosis × bloques × (1+aumento/100)` y `costo = cantidad × precio`. Solo recomienda opciones cuyo stock cubra la cantidad requerida. Compara un escenario base con otro en que cambia la dosis.

[Análisis completo y seguimiento del dato →](docs/ANALISIS_ERP.md)

## 🧭 Modelado de procesos y datos

| Evidencia | Archivo |
|---|---|
| BPMN proceso actual AS-IS (editable) | [`BPMN_AS_IS.bpmn`](docs/BPMN_AS_IS.bpmn) |
| BPMN proceso propuesto TO-BE (editable) | [`BPMN_TO_BE.bpmn`](docs/BPMN_TO_BE.bpmn) |
| Vista previa AS-IS | [Ver diagrama](docs/BPMN_AS_IS.webp) |
| Vista previa TO-BE | [Ver diagrama](docs/BPMN_TO_BE.webp) |
| Entidades, claves, relaciones y ER | [`MODELO_DATOS.md`](docs/MODELO_DATOS.md) |

**Vista previa del proceso TO-BE**

![BPMN TO-BE](docs/BPMN_TO_BE.webp)

Los archivos `.bpmn` pueden abrirse en herramientas compatibles con BPMN 2.0, como bpmn.io o Camunda Modeler.

## 💻 Instalación y ejecución

Requisitos: **Python 3.10 o posterior** y acceso a `pip`. Comandos para **PowerShell (Windows)**:

```powershell
# 1. Ubícate en la carpeta descomprimida del proyecto
cd BLOOM_SOFT_ERP_DJANGO

# 2. Crea un entorno virtual
py -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Instala dependencias
python -m pip install -r requirements.txt

# 4. Configuración local (no subir este archivo a GitHub)
Copy-Item .env.example .env

# 5. Crea tablas y carga catálogos ficticios
python manage.py migrate
python manage.py cargar_demo

# 6. Crea TU cuenta de administrador, sin credenciales predefinidas
python manage.py createsuperuser

# 7. Inicia Django
python manage.py runserver
```

Abre **http://127.0.0.1:8000/ingresar/** y usa el administrador que creaste.

> Si PowerShell bloquea la activación del entorno virtual, puedes ejecutar directamente `.\.venv\Scripts\python.exe manage.py ...` sin cambiar políticas del sistema.

### 🌿 MongoDB Atlas (opcional; evidencia adicional)

El sistema funciona en SQLite de forma local. Para guardar también los tratamientos y movimientos como documentos en MongoDB:

1. Crea un usuario de base de datos en Atlas y permite tu IP de origen.
2. En `.env`, configura `MONGO_URI=mongodb+srv://...` y `MONGO_DB=bloom_soft_erp` (coloca la URI real solo en tu máquina).
3. Registra un tratamiento nuevo. Después de guardar la transacción SQL, el sistema intenta publicar un documento en `flujo_tratamientos`.
4. En **Evidencias → MongoDB**, Django consulta MongoDB con PyMongo usando `find` y muestra los documentos.
5. Para sincronizar tratamientos anteriores, ejecuta `python manage.py sincronizar_mongo`.

**Alcance de la integración:** SQLite es el origen transaccional; MongoDB es una proyección documental de consulta. La replicación es **best effort**, no una transacción distribuida, y exige conexión real con Atlas para obtener evidencia. Este diseño no atribuye falsamente una persistencia exclusivamente MongoDB.

Más información: [Integración oficial Django–MongoDB](https://www.mongodb.com/docs/languages/python/django-mongodb/current/).

## 🧪 Casos de prueba

**Datos de demostración:** `FUN-A = 20 L, $10/L`, `FUN-B = 15 L, $8/L`, bloque `B01`, trabajador `T001`.

| Caso | Acción | Resultado esperado |
|---|---|---|
| ✅ Válido | Aplicar 2 L de FUN-A | Tratamiento creado, stock 20 → 18, salida enlazada, costo $20 |
| ⛔ Excepción | Intentar 100 L de FUN-A | Error, sin guardar tratamiento ni modificar stock |
| 📦 Inventarios | Entrada de 5 L a FUN-A | Stock aumenta 5 L y queda referencia del ingreso |
| 📊 MIS | Consultar período de operación | Aumenta consumo y costo por la transacción |
| 🧠 DSS | Comparar FUN-A y FUN-B con aumento de dosis | Recomienda la alternativa factible menos costosa |

**Sensibilidad con cambio de recomendación:** consume 9 L de `FUN-B` para dejarlo en 6 L. Para tres bloques y dosis de 2 L por bloque, B es más barato en base (6 L), pero al aumentar 20 % ya no tiene stock (requiere 7,2 L); el DSS recomienda A.

Ejecuta las pruebas automáticas:

```powershell
python manage.py test floricola -v 2
```

[**Guía paso a paso de evidencias y sustentación →**](docs/PRUEBAS_Y_SUSTENTACION.md)

## 📁 Estructura del proyecto

```text
BLOOM_SOFT_ERP_DJANGO/
├── bloom_soft/                 # Configuración Django
├── floricola/
│   ├── models.py               # Bloque, Insumo, Tratamiento, Movimiento...
│   ├── services.py             # TPS y reglas de negocio
│   ├── analytics.py            # MIS y DSS
│   ├── mongo_sync.py           # Publicación y consulta PyMongo
│   ├── views.py                # Pantallas y navegación
│   ├── tests.py                # Pruebas automatizadas
│   ├── templates/floricola/    # Interfaz HTML
│   └── static/floricola/       # CSS, SVG y JavaScript
├── docs/                       # BPMN, datos, análisis, pruebas, equipo
├── assets/                     # Identidad visual del README
├── .env.example                # Plantilla sin secretos
├── requirements.txt
└── manage.py
```

## 👥 Equipo y revisión

| Integrante | Participación |
|---|---|
| Matías Aguilera | Integrante del proyecto |
| Daniel Pillajo | Integrante del proyecto |
| Martin Villavicencio | Administrador del repositorio e integración |

Los roles específicos, las tareas asignadas, los **aportes realmente realizados** y sus enlaces a Pull Requests se documentarán con evidencia verificable en [`REGISTRO_EQUIPO.md`](docs/REGISTRO_EQUIPO.md). El proyecto utiliza revisión de cambios mediante ramas y Pull Requests para respetar la protección de `main`.

## 📋 Matriz de evidencias para la rúbrica

| Criterio | Evidencia disponible / por completar |
|---|---|
| ERP, problemas y usuarios | `docs/ANALISIS_ERP.md` |
| TPS integrado y trazabilidad | `services.py`, `models.py`, prueba de operación válida |
| BPMN con responsables, decisión y excepción | `.bpmn` en `docs/` |
| Datos con identificadores y relaciones | `docs/MODELO_DATOS.md` |
| MIS: dos indicadores con fórmula, período y pregunta | Pantalla `/gerencia/mis/` y `analytics.py` |
| DSS: dos alternativas y cambio de supuesto | Pantalla `/gerencia/dss/` |
| Persistencia y MongoDB | SQLite disponible; MongoDB requiere configurar y comprobar Atlas |
| Interfaz y navegación | Plantillas, CSS y autenticación Django |
| Pruebas y excepción | `tests.py` + capturas reales pendientes |
| Roles, contribuciones e integración | `docs/REGISTRO_EQUIPO.md` (aportes/PR por llenar) |
| Publicación segura en GitHub | [`docs/SEGURIDAD_Y_GITHUB.md`](docs/SEGURIDAD_Y_GITHUB.md) |

## 🔐 Seguridad

- Contraseñas gestionadas por Django, **sin usuarios ni claves de fábrica**.
- Autenticación requerida para todas las pantallas.
- Formularios POST protegidos con CSRF.
- `.env`, bases locales y entornos virtuales excluidos de Git.
- La protección de ramas se configura en GitHub; un fork externo **no** altera el repositorio original.

---

<div align="center">

### 🌹 BLOOM SOFT ECUADOR

*Cultivamos innovación · Conectamos procesos · Transformamos información.*

**Fundamentos de Sistemas de Información · Pontificia Universidad Católica del Ecuador · 2026**

</div>
