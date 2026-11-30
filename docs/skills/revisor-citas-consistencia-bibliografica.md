# Revisor De Citas Y Consistencia Bibliográfica

Úsalo cuando el usuario necesite comprobar que las citas del cuerpo coinciden con la bibliografía final, detectar referencias huérfanas, entradas faltantes, datos inconsistentes, fuentes sin DOI/acceso completo, revistas o editoriales depredadoras y mezclas de estilo bibliográfico dentro de un mismo documento.

## Ejemplo de uso

```text
Usa $revisor-citas-consistencia-bibliografica para revisar la consistencia entre citas y bibliografía.
```

## Guía operativa

### Automatización Previa

Reutilizar el informe de `$automatizador-referencias` si corresponde a la misma versión del manuscrito, la misma norma y el mismo alcance. Si falta un informe aplicable, ejecutar el cotejo de citas y bibliografía. Para IEEE, tanto el informe reutilizado como el nuevo cotejo deben corresponder a la obra completa y haberse ejecutado con `--style ieee --strict`. Normalizar las entradas solo si la revisión lo requiere.

### Objetivo

Esta skill comprueba la correspondencia entre las citas del texto y las referencias finales, además de revisar su integridad y consistencia formal.

### Cuándo usarlo

- al final del proceso de escritura
- cuando el manuscrito pasó por varias manos
- cuando existen sospechas de mezcla de estilos
- antes de entrega o publicación

### Flujo de trabajo

1. Identifica la norma bibliográfica activa.
   - En IEEE, cargar la guía de `gestor-referencias-academicas` y comprobar el informe numérico indicado en Automatización previa. Revisar localizadores, números repetidos, orden de primera aparición y rangos heredados; no renumerar ni borrar automáticamente. No confundir formato numérico con cumplimiento IEEE integral.
2. Lista todas las citas del cuerpo.
3. Lista todas las entradas de la bibliografía.
4. Compara ambos conjuntos e identifica citas o referencias faltantes y sobrantes.
5. Comprueba la consistencia de autores, años, títulos, DOI, datos de revista o editorial y formato bibliográfico.
6. Activa `$filtro-editoriales-depredadoras` si aparecen revistas, editoriales, congresos, plataformas o URLs dudosas.
7. Si existe una política editorial adicional, revisa también su cumplimiento y distingue entre error normativo y restricción editorial.

### Validación final

- toda cita tiene referencia
- toda referencia usada aparece citada
- no hay mezcla de estilos
- no hay años o autores inconsistentes
- no hay fuentes clasificadas en rojo por reputación editorial
- si existe una política editorial adicional, queda claramente separada de la norma bibliográfica base

## Recursos incluidos

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../revisor-citas-consistencia-bibliografica/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`revisor-citas-consistencia-bibliografica/SKILL.md`](../../revisor-citas-consistencia-bibliografica/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
