# Evidencias reales — BLOOM SOFT ECUADOR

Capturas del prototipo ejecutado en Codespaces el 10 de diciembre de 2026. Estas imágenes deben incorporarse a este mismo Pull Request antes de fusionarlo.

| Captura | Evidencia |
|---|---|
| [01_inventario_antes.webp](01_inventario_antes.webp) | Inventario de FUN-A: 28 L antes de TR-2 |
| [02_tratamiento_valido.webp](02_tratamiento_valido.webp) | Tratamiento TR-2 registrado: 2 L, $20, movimiento INV-4 |
| [03_inventario_despues.webp](03_inventario_despues.webp) | FUN-A: 28 → 26 L, movimiento INV-4 originado por TR-2 |
| [04_stock_insuficiente.webp](04_stock_insuficiente.webp) | Excepción: 100 L solicitados frente a 26 L disponibles |
| [05_mis_graficos.webp](05_mis_graficos.webp) | MIS: consumo 4 L y costo $40 |
| [05_mis_indicadores.webp](05_mis_indicadores.webp) | MIS: fórmulas, período y preguntas de gestión |
| [06_dss_configuracion.webp](06_dss_configuracion.webp) | DSS: parámetros de alternativas y variación 20 % |
| [06_dss_escenario_base.webp](06_dss_escenario_base.webp) | DSS base: Alfa $60 y Beta $48; ambas viables |
| [06_dss_cambio_supuesto.webp](06_dss_cambio_supuesto.webp) | DSS: aumento 20 %, Beta sin stock suficiente |
| [06_dss_recomendacion_final.webp](06_dss_recomendacion_final.webp) | DSS: recomienda Alfa tras el cambio de supuesto |
| [07_mongodb.webp](07_mongodb.webp) | MongoDB: conectado, 3 documentos frente a 3 tratamientos SQLite |
| [08_pruebas_django.webp](08_pruebas_django.webp) | Django: 17 pruebas automatizadas, resultado OK |

## Capturas reales

### Inventario de FUN-A: 28 L antes de TR-2

![01_inventario_antes.webp](01_inventario_antes.webp)

### Tratamiento TR-2 registrado: 2 L, $20, movimiento INV-4

![02_tratamiento_valido.webp](02_tratamiento_valido.webp)

### FUN-A: 28 → 26 L, movimiento INV-4 originado por TR-2

![03_inventario_despues.webp](03_inventario_despues.webp)

### Excepción: 100 L solicitados frente a 26 L disponibles

![04_stock_insuficiente.webp](04_stock_insuficiente.webp)

### MIS: consumo 4 L y costo $40

![05_mis_graficos.webp](05_mis_graficos.webp)

### MIS: fórmulas, período y preguntas de gestión

![05_mis_indicadores.webp](05_mis_indicadores.webp)

### DSS: parámetros de alternativas y variación 20 %

![06_dss_configuracion.webp](06_dss_configuracion.webp)

### DSS base: Alfa $60 y Beta $48; ambas viables

![06_dss_escenario_base.webp](06_dss_escenario_base.webp)

### DSS: aumento 20 %, Beta sin stock suficiente

![06_dss_cambio_supuesto.webp](06_dss_cambio_supuesto.webp)

### DSS: recomienda Alfa tras el cambio de supuesto

![06_dss_recomendacion_final.webp](06_dss_recomendacion_final.webp)

### MongoDB: conectado, 3 documentos frente a 3 tratamientos SQLite

![07_mongodb.webp](07_mongodb.webp)

### Django: 17 pruebas automatizadas, resultado OK

![08_pruebas_django.webp](08_pruebas_django.webp)

## Notas sobre los resultados

- La primera captura es anterior a TR-2 (no necesariamente a todos los tratamientos históricos).
- El error de stock muestra el rechazo; el Kardex puede verificarse de nuevo para comprobar la ausencia de movimientos adicionales.
- El MIS representa los tratamientos del 01 al 10 de diciembre de 2026.
- La recomendación DSS cambia debido a la restricción real de stock de Beta (6 L frente a 7,2 L requeridos en el escenario aumentado).
- El resultado `Ran 17 tests` y `OK` aparece en la captura final de terminal.
