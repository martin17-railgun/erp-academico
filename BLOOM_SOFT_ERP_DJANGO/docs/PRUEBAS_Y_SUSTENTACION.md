# Evidencias y guion de sustentación — ERP

## Preparación

1. Instala dependencias y ejecuta `python manage.py migrate`.
2. Ejecuta `python manage.py cargar_demo` y crea un administrador con `python manage.py createsuperuser`.
3. Ejecuta `python manage.py runserver` y entra con tu usuario en `http://127.0.0.1:8000/ingresar/`.
4. Si se usa MongoDB, configura `MONGO_URI` en `.env`; comprueba conexión y ejecuta `python manage.py sincronizar_mongo` si ya existen transacciones antiguas.
5. Realiza las capturas **en tu máquina y con resultados reales**, no con imágenes inventadas.

## Caso válido — TPS e integración entre módulos

| Paso | Acción | Resultado esperado | Captura requerida |
|---|---|---|---|
| 1 | Inventario, insumo `FUN-A` | Stock inicial **20.00 L** | Inventario antes |
| 2 | Tratamientos → Nuevo, bloque `B01`, trabajador `T001`, insumo `FUN-A`, cantidad **2.00** | Confirmación de registro | Formulario y aviso |
| 3 | Inventario → `FUN-A` | Stock **18.00 L** | Inventario después |
| 4 | Kardex → nueva salida | `stock_anterior=20`, `stock_posterior=18`, `origen=TR-<id>` | Tabla de movimientos |
| 5 | MIS → período que incluya la fecha | Al menos 2.00 L consumo y $20.00 costo del evento | Panel MIS |
| 6 | Evidencias MongoDB, si configurado | Documento con tratamiento, insumo y movimiento | Página Mongo + Atlas |

**Nota:** si ya realizaste otras operaciones, el stock inicial y los indicadores acumulados serán distintos; registra los valores observados. El ejemplo supone catálogo nuevo y ningún otro movimiento.

## Caso de excepción — Stock insuficiente

| Paso | Acción | Resultado esperado |
|---|---|---|
| 1 | Observar el stock actual de `FUN-A` | 18.00 L si se ejecutó exactamente el caso anterior. |
| 2 | Intentar registrar otro tratamiento con cantidad **100.00 L** | Mensaje de error «Stock insuficiente». |
| 3 | Volver al inventario | No cambia la existencia. |
| 4 | Consultar tratamientos y Kardex | No aparecen registros nuevos derivados del intento fallido. |

Se comprueba que la validación **evita persistir una operación inválida** y mantiene la coherencia entre módulos.

## Operación propia de inventarios

Usa **Inventario → Ingreso de insumo**, registra `FUN-A`, `5.00 L` y una referencia como `COMPRA-001`. La existencia aumenta en cinco litros y aparece una entrada de inventario sin `tratamiento_id`, con referencia de compra.

## DSS — decisión sensible al supuesto

1. Parte de datos demo y consume 9.00 L de `FUN-B` para reducir su stock de 15.00 L a 6.00 L.
2. Abre **DSS**: A=`FUN-A`, B=`FUN-B`, dosis 2.00 L por bloque para ambas, 3 bloques, aumento 20%.
3. Base: B cuesta $48 y es viable con 6 L; A cuesta $60 → **B recomendada**.
4. Sensibilidad: B necesitaría 7.20 L, supera sus 6 L; A sigue siendo viable → **A recomendada**.
5. Explica que la restricción de disponibilidad modifica la recomendación.

**Advertencia:** si ya modificaste `FUN-A` o `FUN-B`, las recomendaciones pueden cambiar. Este caso reproduce los valores si se respetan exactamente las operaciones descritas.

## Pruebas automatizadas

```powershell
python manage.py test floricola -v 2
```

Incluyen casos válidos, excepción, entradas, indicadores, simulaciones y escenarios sin alternativas viables. No declares que «todas pasaron» antes de ejecutar el comando y guardar su captura real.

## Evidencias mínimas para el README

| Evidencia requerida por el docente | Archivo / lugar sugerido |
|---|---|
| Captura del tratamiento válido | `docs/evidencias/tps_valido.png` |
| Inventario antes y después | `docs/evidencias/stock_antes.png`, `stock_despues.png` |
| Excepción | `docs/evidencias/stock_insuficiente.png` |
| MIS con período e indicadores | `docs/evidencias/mis.png` |
| DSS base y sensibilidad | `docs/evidencias/dss.png` |
| MongoDB documentos si se usa | `docs/evidencias/mongo.png` |
| Resultados de pruebas Django | `docs/evidencias/tests.png` |
| BPMN AS-IS y TO-BE | `docs/BPMN_AS_IS.bpmn`, `docs/BPMN_TO_BE.bpmn` |
| Modelo de datos | `docs/MODELO_DATOS.md` |
| Roles, tareas y enlaces | `docs/REGISTRO_EQUIPO.md` |

## Guion corto para tres participantes (distribución sugerida)

- **Parte 1 (análisis):** describir la empresa, el problema, los actores y por qué es ERP; mostrar BPMN antes/después y modelo de datos.
- **Parte 2 (operación):** registrar tratamiento válido, verificar salida de inventario, costeo y excepción sin stock; explicar transacción y claves.
- **Parte 3 (gerencia y cierre):** indicadores MIS, fórmula y período; comparar alternativas DSS y variar supuesto; demostrar persistencia MongoDB si está habilitada, pruebas y conclusiones.

La distribución definitiva y los aportes reales del equipo deben registrarse en `REGISTRO_EQUIPO.md`.
