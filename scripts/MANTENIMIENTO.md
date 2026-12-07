# Cómo se mantiene este perfil

| Herramienta | Qué hace | Cuándo |
|---|---|---|
| `scripts/inventario.py` | Compara cada repositorio público con la última base guardada | Antes de tocar nada |
| `scripts/inventario.py --guardar` | Fija la base y anota las diferencias en el historial | Después de publicar los cambios |
| `scripts/audit_perfil.py` | Contradicciones entre el perfil y GitHub; lista lo que hay que releer | Antes y después de editar |
| `scripts/check_coherence.py` | Coherencia interna (enlaces, cajas de los SVG, guía de programas) | Antes de cada commit (también en CI) |
| `scripts/graphic_names.py` | Resella los SVG para que GitHub no sirva imágenes en caché | Tras tocar un SVG |

Se ejecutan con `python -X utf8`. Requieren `gh` autenticado los dos primeros.

## Registros

- [Inventario](../docs/data/inventario.md): nombres, versiones, releases, skills y contadores de cada repositorio.
- [Historial](../docs/data/HISTORIAL.md): qué cambió y cuándo.

## Orden

1. `inventario.py` y `audit_perfil.py`.
2. Releer en su repositorio cada cambio señalado.
3. Corregir buscando el valor anterior en los 22 idiomas, los documentos y los SVG.
4. `graphic_names.py`, `check_coherence.py` y `audit_perfil.py` sin errores.
5. Publicar y mirar los gráficos publicados.
6. `inventario.py --guardar`, anotar en el historial y publicar.

## Lo que ninguna herramienta comprueba

La calidad de las traducciones, el diseño visual de los gráficos y si la prosa de cada fila sigue siendo cierta.

## Especialistas

| Límite | Agente | Skill | Medición |
|---|---|---|---|
| Errores antiguos y prosa | `auditor-veracidad-perfil` | `perfil-veracidad` | `audit_perfil.py` |
| Calidad de traducciones | `revisor-traducciones` | `perfil-traducciones` | `audit_traducciones.py` |
| Diseño de los gráficos | `revisor-graficos` | `perfil-graficos` | `visual_svg.py` |

Agentes y skills viven en la carpeta `.claude` del autor, fuera de este repositorio.
