# Evidencias reales — BLOOM SOFT ECUADOR

Capturas del prototipo Django ejecutado en GitHub Codespaces (10 de diciembre de 2026).

| Archivo | Evidencia |
|---|---|
| [01_inventario_antes.webp](01_inventario_antes.webp) | **Inventario antes.** FUN-A tiene 28,00 L antes de registrar TR-2. |
| [02_tratamiento_valido.webp](02_tratamiento_valido.webp) | **TPS: tratamiento válido.** TR-2 consume 2 L de FUN-A y genera INV-4 ($20,00). |
| [03_inventario_despues.webp](03_inventario_despues.webp) | **Inventario después.** FUN-A pasa de 28,00 a 26,00 L; INV-4 queda vinculado a TR-2. |
| [04_stock_insuficiente.webp](04_stock_insuficiente.webp) | **Regla de negocio.** Se rechazan 100 L de FUN-A al existir 26 L disponibles. |
| [05_mis_graficos.webp](05_mis_graficos.webp) | **MIS: gráficos.** Consumo de 4 L, costo $40,00, entre 01/12 y 10/12/2026. |
| [05_mis_indicadores.webp](05_mis_indicadores.webp) | **MIS: indicadores.** Dos indicadores con fórmulas y preguntas de gestión. |
| [06_dss_configuracion.webp](06_dss_configuracion.webp) | **DSS: escenario.** Comparación de FUN-A y FUN-B, 2 L por bloque, 3 bloques, aumento del 20 %. |
| [06_dss_escenario_base.webp](06_dss_escenario_base.webp) | **DSS: alternativas.** Fungicida Alfa $60,00 y Beta $48,00; ambas factibles. |
| [06_dss_cambio_supuesto.webp](06_dss_cambio_supuesto.webp) | **DSS: cambio de supuesto.** Con +20 %, Beta requiere 7,2 L y no cumple la restricción de inventario. |
| [06_dss_recomendacion_final.webp](06_dss_recomendacion_final.webp) | **DSS: recomendación.** La recomendación cambia a Alfa por disponibilidad de stock. |
| [07_mongodb.webp](07_mongodb.webp) | **MongoDB: persistencia.** MongoDB aparece conectado; tres documentos frente a tres tratamientos en SQLite. |
| [08_pruebas_django.webp](08_pruebas_django.webp) | **Pruebas automatizadas.** 17 pruebas ejecutadas en Codespaces; resultado final OK. |

## Capturas

### Inventario antes

FUN-A tiene 28,00 L antes de registrar TR-2.

![Inventario antes](01_inventario_antes.webp)

### TPS: tratamiento válido

TR-2 consume 2 L de FUN-A y genera INV-4 ($20,00).

![TPS: tratamiento válido](02_tratamiento_valido.webp)

### Inventario después

FUN-A pasa de 28,00 a 26,00 L; INV-4 queda vinculado a TR-2.

![Inventario después](03_inventario_despues.webp)

### Regla de negocio

Se rechazan 100 L de FUN-A al existir 26 L disponibles.

![Regla de negocio](04_stock_insuficiente.webp)

### MIS: gráficos

Consumo de 4 L, costo $40,00, entre 01/12 y 10/12/2026.

![MIS: gráficos](05_mis_graficos.webp)

### MIS: indicadores

Dos indicadores con fórmulas y preguntas de gestión.

![MIS: indicadores](05_mis_indicadores.webp)

### DSS: escenario

Comparación de FUN-A y FUN-B, 2 L por bloque, 3 bloques, aumento del 20 %.

![DSS: escenario](06_dss_configuracion.webp)

### DSS: alternativas

Fungicida Alfa $60,00 y Beta $48,00; ambas factibles.

![DSS: alternativas](06_dss_escenario_base.webp)

### DSS: cambio de supuesto

Con +20 %, Beta requiere 7,2 L y no cumple la restricción de inventario.

![DSS: cambio de supuesto](06_dss_cambio_supuesto.webp)

### DSS: recomendación

La recomendación cambia a Alfa por disponibilidad de stock.

![DSS: recomendación](06_dss_recomendacion_final.webp)

### MongoDB: persistencia

MongoDB aparece conectado; tres documentos frente a tres tratamientos en SQLite.

![MongoDB: persistencia](07_mongodb.webp)

### Pruebas automatizadas

17 pruebas ejecutadas en Codespaces; resultado final OK.

![Pruebas automatizadas](08_pruebas_django.webp)


## Alcance

- La primera captura refleja el estado de FUN-A antes de TR-2, no antes de todos los registros históricos.
- La pantalla de error muestra que se rechaza la cantidad solicitada; para acreditar que no hubo movimiento posterior conviene contrastar también el Kardex.
- El MIS registra 4 L y $40 en el período mostrado.
- En el DSS, Beta tiene 6 L; con la dosis incrementada necesita 7,2 L y deja de ser factible.
- Las pruebas de Django muestran `Ran 17 tests` y `OK`.
