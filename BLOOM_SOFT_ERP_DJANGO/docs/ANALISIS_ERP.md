# Análisis del sistema de información — BLOOM SOFT ECUADOR

## 1. Contexto del negocio

La empresa florícola ficticia BLOOM SOFT ECUADOR produce, clasifica y comercializa rosas. Sus principales problemas son registros físicos deteriorables por la humedad, retrasos de postcosecha, control manual de insumos, dificultad para determinar costos por variedad y trazabilidad limitada de tratamientos.

## 2. Actores y necesidades de información

| Actor | Necesidad para operar, supervisar o decidir |
|---|---|
| Trabajador de producción | Bloque asignado, insumo y cantidad aplicada; registro de tallos. |
| Encargado de inventarios | Existencias, entradas, salidas y referencias de cada movimiento. |
| Administración | Actividades, productividad laboral y costos de insumos y mano de obra. |
| Gerencia | Tendencias, costos de consumo y comparación de alternativas. |
| Administrador del ERP | Configuración de catálogos, usuarios y verificación de integridad. |

## 3. ¿Por qué constituye un ERP?

Porque las operaciones no se mantienen aisladas: el tratamiento registrado desde **Producción** valida existencias en **Inventarios**, actualiza stock, genera un movimiento con referencia al tratamiento y registra un costo disponible para **Administración y Gerencia**. Todas estas entidades comparten un modelo de datos y claves relacionadas.

## 4. Evidencia completa: seguimiento de un dato

**Dato de origen:** cantidad 2.00 litros del insumo `FUN-A` aplicada en `B01` por `T001`.

1. **TPS** recibe los datos y valida que la cantidad sea positiva, el insumo esté activo y exista stock suficiente.
2. **Operación atómica SQL** inserta `Tratamiento` (2.00 L × $10.00 = $20.00), reduce stock de 20.00 a 18.00 y genera `MovimientoInventario` de tipo SALIDA con `tratamiento_id`.
3. **MIS** consulta el período de esa fecha: suma 2.00 L al indicador de consumo y $20.00 al indicador de costo.
4. **DSS** utiliza las existencias actualizadas y el precio del mismo catálogo de insumos para decidir entre alternativas de tratamiento, y recalcula la elección si aumenta la dosis.
5. **MongoDB opcional** publica una proyección documental del tratamiento y su movimiento, y la pantalla Evidencias consulta esa colección a través de PyMongo.

## 5. MIS: definición exacta de indicadores

| Indicador | Fórmula | Período | Pregunta de gestión |
|---|---|---|---|
| Consumo total | `SUM(Tratamiento.cantidad)` | Fechas inicial y final seleccionadas, ambas incluidas | ¿Cuántas unidades se aplicaron en los tratamientos del período? |
| Costo de insumos consumidos | `SUM(Tratamiento.costo_total)`; `costo_total = cantidad × costo_unitario_al_registrar` | Mismo intervalo | ¿Cuánto dinero representó el consumo de insumos? |

Los insumos de demostración utilizan litros; si se incorporan distintas unidades de medida, la gerencia debe filtrar o agrupar por unidad en lugar de sumar medidas incompatibles.

**Indicadores adicionales:** suma de tallos cosechados, costo de mano de obra a destajo y número de tratamientos.

## 6. DSS: decisión, restricciones y sensibilidad

**Decisión:** elegir entre fungicida A y B para tratar `N` bloques. Se supone que ambas alternativas son técnicamente adecuadas para el mismo tratamiento; la eficacia agronómica real debe ser validada por personal competente. Las alternativas deben compartir unidad de medida.

**Información real del ERP:** `Insumo.stock`, `Insumo.costo_unitario` y lista de insumos activos de tipo fungicida.

**Supuestos:** dosis por bloque de cada alternativa, número de bloques y variación porcentual.

- `cantidad_requerida = dosis_por_bloque × numero_bloques × (1 + aumento/100)`.
- `costo_estimado = cantidad_requerida × costo_unitario`.
- **Restricción:** `stock >= cantidad_requerida`.
- **Recomendación:** alternativa factible de costo menor. Si ninguna es factible, recomendar reabastecer o revisar el escenario.

### Caso de sensibilidad donde cambia la elección

Con los datos de demostración, `FUN-A` cuesta $10/L y `FUN-B` cuesta $8/L. Primero registra un tratamiento con `FUN-B` por 9 L para dejar su stock en 6 L. Luego en el DSS compara ambos insumos para 3 bloques y dosis de 2 L/bloque, con aumento de 20%.

- Base: 6 L requeridos. A cuesta $60; B cuesta $48, y ambas alternativas tienen stock → **B**.
- Sensibilidad: 7.20 L requeridos. A cuesta $72 y es viable; B cuesta $57.60 pero queda sin stock → **A**.
- El cambio está justificado por la restricción de disponibilidad, no por el precio nominal.

## 7. Medición de impacto empresarial

El prototipo permite demostrar cambios de stock, registro trazable y reportes. Los siguientes son **indicadores propuestos de impacto**, todavía no medidos en una empresa real:

| Métrica | Cómo medirla |
|---|---|
| Tiempo de registro | Segundos por operación antes y después de digitalizar. |
| Incidentes sin trazabilidad | Movimientos sin referencia al evento que los originó. |
| Diferencia de inventario | Desviación entre stock digital y conteo físico. |
| Tiempo para reportar | Minutos necesarios para preparar un resumen gerencial. |

Ningún porcentaje de mejora se considera comprobado sin mediciones antes/después.

## 8. Seguridad y límites

El prototipo utiliza inicio de sesión de Django, formularios protegidos con CSRF, reglas de negocio en servicios y transacciones atómicas sobre SQLite. Es un prototipo académico: no se presenta como solución de producción ni como evidencia de mejora empresarial real. La sincronización opcional a MongoDB no es una transacción distribuida con SQLite.
