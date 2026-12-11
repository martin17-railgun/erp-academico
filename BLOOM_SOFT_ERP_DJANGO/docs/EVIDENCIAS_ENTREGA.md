# Estado de evidencias para la entrega — BLOOM SOFT ECUADOR

**Revisión:** 10 de diciembre de 2026.  
**Repositorio:** https://github.com/martin17-railgun/erp-academico  
**Asignatura:** Fundamentos de Sistemas de Información — proyecto final.

## 1. Lo que ya está documentado en GitHub

| Evidencia requerida | Ubicación real | Estado |
|---|---|---|
| Descripción de la empresa y módulos | [README raíz](../../README.md), [README del ERP](../README.md) | Documentada |
| Flujo TPS entre Producción e Inventarios | [ANALISIS_ERP.md](ANALISIS_ERP.md) y [PRUEBAS_Y_SUSTENTACION.md](PRUEBAS_Y_SUSTENTACION.md) | Código y guía presentes |
| Indicadores MIS: fórmula, período y pregunta | [ANALISIS_ERP.md](ANALISIS_ERP.md) | Documentado |
| DSS: dos alternativas y sensibilidad | [ANALISIS_ERP.md](ANALISIS_ERP.md) | Documentado |
| BPMN AS-IS y TO-BE | [BPMN_AS_IS.bpmn](BPMN_AS_IS.bpmn), [BPMN_TO_BE.bpmn](BPMN_TO_BE.bpmn) y vistas previas | Archivos presentes |
| Modelo relacional, claves y trazabilidad | [MODELO_DATOS.md](MODELO_DATOS.md) | Documentado |
| Cómo ejecutar y reproducir pruebas | [README raíz](../../README.md) | Documentado |
| Código de pruebas automatizadas | [tests.py](../floricola/tests.py), [tests_seguridad.py](../floricola/tests_seguridad.py) | Archivos presentes; falta resultado de ejecución |
| Aportes de cada integrante | [REGISTRO_EQUIPO.md](REGISTRO_EQUIPO.md) | Pendiente de completar con hechos verificados |
| Persistencia documental MongoDB | [mongo_sync.py](../floricola/mongo_sync.py) y vista Evidencias | Código presente; requiere demostrar conexión real |

## 2. Evidencias visuales que faltan subir

**Estado verificado:** no existe todavía la carpeta `docs/evidencias/` con capturas de pruebas reales en `main`. Crea esta carpeta y agrega capturas **de tu ejecución**, ocultando datos sensibles. La siguiente tabla es una lista de tareas, **no una declaración de pruebas aprobadas**.

- [ ] `docs/evidencias/01_inventario_antes.png`: stock de FUN-A antes del tratamiento.
- [ ] `docs/evidencias/02_tps_valido.png`: registro confirmado de 2 litros de FUN-A.
- [ ] `docs/evidencias/03_inventario_despues.png`: stock posterior y movimiento con el ID de tratamiento.
- [ ] `docs/evidencias/04_stock_insuficiente.png`: error al solicitar 100 litros; comprobar que stock y registros no cambiaron.
- [ ] `docs/evidencias/05_mis.png`: fechas que incluyan el tratamiento y dos indicadores calculados.
- [ ] `docs/evidencias/06_dss_base_sensibilidad.png`: comparación de los dos fungicidas, recomendación antes/después del 20 % y restricciones de stock.
- [ ] `docs/evidencias/07_mongodb.png`: pantalla de Evidencias y lectura de documentos reales, únicamente si MongoDB está conectado.
- [ ] `docs/evidencias/08_pruebas_automaticas.png`: salida real de `python manage.py test floricola -v 2` (si ejecutan sin errores).

### Recorrido más corto para capturas

1. Abre Codespaces y ejecuta el ERP desde `BLOOM_SOFT_ERP_DJANGO`.
2. Consulta el stock actual de FUN-A (no presupongas que sigue siendo 20 litros); toma la primera captura.
3. Registra un tratamiento válido con una cantidad menor al stock; captura la confirmación, la nueva existencia y el movimiento de salida enlazado.
4. Intenta usar 100 litros o una cantidad mayor al stock; captura el error y comprueba que no haya cambios.
5. Consulta MIS eligiendo un período que **incluya la fecha real del tratamiento**; captura indicadores y gráficos.
6. En DSS, compara FUN-A y FUN-B con 3 bloques, dosis 2 litros y aumento 20 %. Si los stocks ya cambiaron, registra los valores que realmente aparecen y explica la recomendación real.
7. En MongoDB, con MONGO_URI e IP autorizada, ejecuta `python manage.py sincronizar_mongo` y consulta Evidencias; **no muestres la URI ni contraseñas**.
8. Ejecuta `python manage.py check` y `python manage.py test floricola -v 2`, y captura los resultados.
9. Sube las imágenes mediante una rama y Pull Request; agrega enlaces a las capturas desde el README.

## 3. Revisión antes de pulsar «Agregar entrega»

- [ ] Los tres integrantes verificaron sus nombres, roles, tareas realizadas y enlaces.
- [ ] Las capturas efectivamente aparecen en GitHub y son legibles.
- [ ] Las credenciales de demostración incluidas para la evaluación son exclusivas de este entorno; no se reutilizan en servicios reales. No publicar tokens ni URI de MongoDB.
- [ ] El docente puede leer el repositorio y ejecutar las instrucciones.
- [ ] El archivo de portada (si se adjunta) identifica la empresa y tiene el enlace correcto.

**No se deben inventar ni simular resultados que no se hayan ejecutado.**
