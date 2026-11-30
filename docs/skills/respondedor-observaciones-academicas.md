# Respondedor De Observaciones Académicas

Úsalo cuando el usuario necesite responder observaciones de tutor, jurado, editor, evaluador o par revisor, convirtiendo comentarios dispersos en una matriz de cambios, plan de respuesta y ajustes concretos al manuscrito.

## Ejemplo de uso

```text
Usa $respondedor-observaciones-academicas para organizar estas observaciones y proponer respuestas y cambios.
```

## Guía operativa

### Automatización Previa

Si las observaciones llegan como lista, texto pegado, dictamen o comentarios dispersos, ejecutar primero `scripts/observaciones_a_matriz.py` para construir una matriz con ID, tipo, severidad, acción sugerida y estado. Luego redactar la respuesta académica con trazabilidad.

### Objetivo

Esta skill convierte los comentarios recibidos en un plan de trabajo trazable. Ordena y clasifica las observaciones, prepara respuestas y las vincula con cambios concretos en el manuscrito.

### Cuándo usarlo

- después de recibir comentarios de tutor o jurado
- tras revisión editorial o arbitraje
- cuando hay observaciones mezcladas o contradictorias
- cuando se necesita redactar carta o matriz de respuesta

### Flujo de trabajo

1. Recopila el conjunto completo de observaciones.
2. Ordénalas según su prioridad y clasifícalas por tipo.
3. Separa los cambios requeridos, los que admiten discusión y las solicitudes de aclaración.
4. Redacta una respuesta técnica y respetuosa para cada observación.
5. Asocia cada respuesta con la acción correspondiente en el manuscrito.

### Salida esperada

- matriz de observaciones
- propuesta de respuesta
- plan de cambios
- lista de puntos pendientes

### Validación final

- ninguna observación importante queda sin respuesta
- las respuestas son claras y profesionales
- cada observación tiene acción asociada o justificación

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/observaciones_a_matriz.py`](../../respondedor-observaciones-academicas/scripts/observaciones_a_matriz.py) | Recurso auxiliar: Observaciones a matriz. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../respondedor-observaciones-academicas/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`respondedor-observaciones-academicas/SKILL.md`](../../respondedor-observaciones-academicas/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
