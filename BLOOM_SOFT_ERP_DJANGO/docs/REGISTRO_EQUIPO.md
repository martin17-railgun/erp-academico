# Registro de roles, tareas, aportes e integración

**Proyecto:** BLOOM SOFT ECUADOR — ERP con Django.  
**Equipo:** Martin Villavicencio, Matías Aguilera y Daniel Pillajo.  
**Fecha de actualización:** 10/12/2026.

Los roles de trabajo fueron identificados por el equipo: **Martin como administrador; Matías en Producción y procesos; Daniel en Inventarios y análisis gerencial**. La tabla distingue las responsabilidades de cada rol de la evidencia de autoría individual. Los archivos y capturas demuestran funcionalidades terminadas, pero no prueban por sí solos quién programó cada una.

| Integrante | Rol en el equipo | Responsabilidades asociadas al rol | Aporte o participación que se puede respaldar | Evidencia verificable |
|---|---|---|---|---|
| **Martin Villavicencio** | **Administrador del proyecto e integración** | Administrar el repositorio, organizar ramas y Pull Requests, revisar integración, coordinar verificación del ERP y accesibilidad para el docente. | Administración del repositorio mediante la cuenta `martin17-railgun`, integraciones publicadas, organización y carga de capturas reales de pruebas; comprobación en Codespaces de **17 pruebas Django con resultado OK**. | [PR #7: identificación TPS](https://github.com/martin17-railgun/erp-academico/pull/7), [PR #8: gráficos](https://github.com/martin17-railgun/erp-academico/pull/8), [PR #10: evidencias](https://github.com/martin17-railgun/erp-academico/pull/10), [captura de pruebas](evidencias/08_pruebas_django.webp). |
| **Matías Aguilera** | **Producción y procesos (TPS)** | Definir y explicar los flujos de cosechas y tratamientos; validar reglas de cantidad positiva, existencia suficiente y registro del responsable; revisar BPMN AS-IS y TO-BE; documentar la excepción de stock. | **Área asignada por el equipo. Aporte personal específico por confirmar con Matías.** Las funcionalidades y los diagramas existen y están demostrados, pero los commits disponibles no bastan para atribuirle autoría individual. | [Tratamientos y cosechas](../floricola/views.py), [BPMN TO-BE](BPMN_TO_BE.bpmn), [registro válido](evidencias/02_tratamiento_valido.webp), [excepción](evidencias/04_stock_insuficiente.webp). |
| **Daniel Pillajo** | **Inventarios y análisis gerencial (MIS/DSS)** | Revisar entradas, salidas y trazabilidad del Kardex; comprobar el descuento de stock causado por tratamientos; explicar los indicadores MIS, la comparación DSS y las restricciones de inventario. | **Área asignada por el equipo. Aporte personal específico por confirmar con Daniel.** El funcionamiento está respaldado por las capturas, sin que ello identifique su autoría en los commits. | [Modelo de datos](MODELO_DATOS.md), [stock posterior y movimiento](evidencias/03_inventario_despues.webp), [MIS](evidencias/05_mis_graficos.webp), [DSS](evidencias/06_dss_recomendacion_final.webp). |

> **Confirmación de aportes antes de entregar:** Matías y Daniel deben revisar la descripción de su rol y precisar qué tareas ejecutaron personalmente (código, pruebas, análisis, documentación, revisión u otras). Si varios trabajaron usando una sola cuenta o Codespace, se puede aclarar, pero no se deben inventar commits personales.

## Evidencia de trabajo identificable en el repositorio

Las siguientes integraciones **sí constan en GitHub**; esto prueba cambios versionados pero **no identifica por sí solo qué miembro del equipo ejecutó cada tarea**. Los PR aparecen publicados desde la cuenta `martin17-railgun`. Cada integrante debe describir honestamente su contribución concreta y enlazar la evidencia correspondiente.

| Evidencia | Cambios demostrables en GitHub | Cuenta que publicó el PR |
|---|---|---|
| [PR #2](https://github.com/martin17-railgun/erp-academico/pull/2) | ERP Django, integración MongoDB y documentación inicial | `martin17-railgun` |
| [PR #4](https://github.com/martin17-railgun/erp-academico/pull/4) | Gráficas, tipografía y accesos rápidos | `martin17-railgun` |
| [PR #5](https://github.com/martin17-railgun/erp-academico/pull/5) | Archivos BPMN AS-IS y TO-BE | `martin17-railgun` |
| [PR #7](https://github.com/martin17-railgun/erp-academico/pull/7) | Identificación TPS en el menú | `martin17-railgun` |
| [PR #8](https://github.com/martin17-railgun/erp-academico/pull/8) | Gráficas SVG MIS, DSS e Inicio | `martin17-railgun` |

**Nota de autoría:** Martin aparece como responsable de administración e integración con evidencia en el repositorio. Las funciones asociadas a Producción y a Inventarios/MIS/DSS están documentadas, pero la contribución personal de Matías y Daniel debe confirmarse con ellos. Si varias personas utilizaron una misma cuenta o Codespace, anotarlo explícitamente.

## Protocolo de revisión e integración en GitHub

1. Cada participante crea su rama desde `main` (o la rama principal real).
2. Cada rama contiene commits específicos y mensajes explicativos.
3. Cada participante abre un Pull Request indicando qué cambió y cómo lo probó.
4. La persona revisora verifica estructura, reglas del negocio, mensajes, y las pruebas `python manage.py test`.
5. Si las reglas exigen otra aprobación, la realiza una persona autorizada distinta del autor.
6. Tras aceptar cambios, se integra en la rama protegida y se documenta el enlace al PR.

## Registro de revisiones (completar con evidencias reales)

| PR | Autor | Revisor | Resultado de pruebas | Decisión y fecha |
|---|---|---|---|---|
| [PR #7](https://github.com/martin17-railgun/erp-academico/pull/7) | `martin17-railgun` | Revisor individual no documentado | Interfaz TPS incorporada | Integrado en `main` |
| [PR #8](https://github.com/martin17-railgun/erp-academico/pull/8) | `martin17-railgun` | Revisor individual no documentado | Barras SVG incorporadas al MIS/DSS | Integrado en `main` |
| [PR #10](https://github.com/martin17-railgun/erp-academico/pull/10) | `martin17-railgun` | Revisor individual no documentado | [17 pruebas OK](evidencias/08_pruebas_django.webp), captura tomada en Codespaces | Evidencias integradas en `main` |

**No** publiques contraseñas, URI de MongoDB ni `.env`. Las evidencias deben ocultar datos sensibles.
