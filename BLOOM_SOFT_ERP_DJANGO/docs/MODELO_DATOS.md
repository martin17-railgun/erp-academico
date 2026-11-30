# Modelo de datos — BLOOM SOFT ECUADOR

## Diagrama entidad–relación

```mermaid
erDiagram
    BLOQUE ||--o{ COSECHA : produce
    BLOQUE ||--o{ TRATAMIENTO : recibe
    VARIEDAD ||--o{ COSECHA : clasifica
    TRABAJADOR ||--o{ COSECHA : registra
    TRABAJADOR ||--o{ TRATAMIENTO : aplica
    INSUMO ||--o{ TRATAMIENTO : utilizado
    INSUMO ||--o{ MOVIMIENTO_INVENTARIO : afecta
    TRATAMIENTO |o--o| MOVIMIENTO_INVENTARIO : origina_salida

    BLOQUE {
        bigint id PK
        string codigo UK
        string nombre
        decimal superficie_ha
    }
    VARIEDAD {
        bigint id PK
        string nombre UK
    }
    TRABAJADOR {
        bigint id PK
        string codigo UK
        string nombre
        decimal tarifa_tallo
    }
    INSUMO {
        bigint id PK
        string codigo UK
        string nombre
        string categoria
        string unidad
        decimal stock
        decimal stock_minimo
        decimal costo_unitario
    }
    COSECHA {
        bigint id PK
        bigint bloque_id FK
        bigint variedad_id FK
        bigint trabajador_id FK
        int tallos
        date fecha
        decimal costo_mano_obra
    }
    TRATAMIENTO {
        bigint id PK
        bigint bloque_id FK
        bigint trabajador_id FK
        bigint insumo_id FK
        decimal cantidad
        date fecha
        decimal costo_unitario_aplicado
        decimal costo_total
    }
    MOVIMIENTO_INVENTARIO {
        bigint id PK
        bigint insumo_id FK
        bigint tratamiento_id FK "nullable unique"
        string tipo
        decimal cantidad
        decimal stock_anterior
        decimal stock_posterior
        string referencia
    }
```

## Identificadores y reglas

| Entidad | Clave primaria | Identificador de negocio | Relaciones |
|---|---|---|---|
| Bloque | `id` | `codigo` único | Cosechas, tratamientos |
| Variedad | `id` | `nombre` único | Cosechas |
| Trabajador | `id` | `codigo` único | Cosechas, tratamientos |
| Insumo | `id` | `codigo` único | Tratamientos, movimientos |
| Cosecha | `id` | — | FK bloque, variedad, trabajador |
| Tratamiento | `id` | `TR-<id>` (visual) | FK bloque, trabajador, insumo |
| MovimientoInventario | `id` | `INV-<id>` (visual) | FK insumo; OneToOne tratamiento nullable |

La **salida** generada por un tratamiento mantiene `movimiento.tratamiento_id = tratamiento.id`, con stock anterior y posterior. Las **entradas** no provienen de un tratamiento; por ello `tratamiento_id` es nulo y se exige una referencia de ingreso desde el formulario.

> **Nota de precisión:** En la relación de trazabilidad, cada tratamiento registrado por el servicio TPS tiene exactamente un movimiento de salida; las entradas de inventario no tienen tratamiento. El campo es opcional en la base para permitir ambos tipos.

## Cómo verificarlo en Django

```powershell
python manage.py shell
```

```python
from floricola.models import Tratamiento
tr = Tratamiento.objects.select_related('movimiento', 'insumo').latest('id')
print(tr.id, tr.insumo.nombre, tr.cantidad)
print(tr.movimiento.tratamiento_id, tr.movimiento.stock_anterior, tr.movimiento.stock_posterior)
```

Para MongoDB, la colección `flujo_tratamientos` contiene una proyección documental con `tratamiento_id`, el insumo y `movimiento.origen_tratamiento_id`.
