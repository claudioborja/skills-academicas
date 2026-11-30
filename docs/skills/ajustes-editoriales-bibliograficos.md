# Ajustes Editoriales Bibliográficos

Úsalo cuando el usuario necesite aplicar reglas editoriales o institucionales adicionales sobre citas y bibliografía, más estrictas o diferentes de la norma base, por ejemplo prohibir referencias sin fecha, exigir tipos de fuente concretos, vetar ciertas clases de documentos o adaptar el manuscrito a criterios de un editor, revista o universidad.

## Ejemplo de uso

```text
Usa $ajustes-editoriales-bibliograficos para adaptar estas citas y referencias a las exigencias del editor.
```

## Guía operativa

### Objetivo

Esta skill aplica los requisitos editoriales del proyecto, la revista o la institución sobre la norma bibliográfica elegida. No reemplaza APA, IEEE ni otra norma: ajusta su aplicación a esas exigencias particulares.

### Cuándo usarlo

Actívalo cuando:

- el editor imponga reglas más estrictas que la norma
- la revista o universidad tenga restricciones adicionales
- haya que prohibir referencias sin fecha, sin DOI o sin texto completo
- el usuario necesite adaptar bibliografía ya hecha a políticas editoriales específicas

### Regla central

Registra las restricciones en el perfil vigente del proyecto, siguiendo `../editor-en-jefe/references/perfiles-editoriales.md`. No dupliques criterios de un protocolo metodológico activo ni los vuelvas más estrictos por iniciativa propia.

Identifica primero la norma bibliográfica de base y luego aplica la política editorial adicional. Mantén separados ambos niveles al revisar y justificar los cambios.

### Tipos de ajustes editoriales frecuentes

- prohibir `(s.f.)`, `(n.d.)` o referencias sin año verificable
- exigir solo fuentes con texto completo consultado
- exigir verificación con `$filtro-editoriales-depredadoras` antes de aceptar revistas, editoriales, congresos o plataformas
- excluir revistas, editoriales, congresos o sitios clonados clasificados en rojo
- excluir blogs, páginas institucionales débiles o documentos sin arbitraje
- exigir bibliografía reciente salvo fuentes fundacionales justificadas
- restringir idiomas o tipos documentales

### Flujo de trabajo

1. Identifica la norma bibliográfica de base.
2. Registra los requisitos editoriales adicionales.
3. Revisa el manuscrito y la bibliografía con ambos criterios.
4. Señala los incumplimientos como editoriales, no como errores de la norma base.
5. Corrige, sustituye o elimina las entradas que corresponda.

### Salida esperada

- lista de reglas editoriales aplicadas
- referencias y citas corregidas
- observaciones sobre conflictos entre norma y política editorial
- lista de fuentes descartadas por criterio editorial

### Validación final

- la norma base sigue reconocible
- las reglas editoriales adicionales quedaron cumplidas
- no se mezclan justificaciones normativas con decisiones editoriales
- el manuscrito final responde al estándar real de entrega

### Referencias de apoyo

- Para distinguir norma y política editorial: lee [references/norma-vs-politica-editorial.md](../../ajustes-editoriales-bibliograficos/references/norma-vs-politica-editorial.md).

## Recursos incluidos

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/norma-vs-politica-editorial.md`](../../ajustes-editoriales-bibliograficos/references/norma-vs-politica-editorial.md) | Norma vs política editorial |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../ajustes-editoriales-bibliograficos/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`ajustes-editoriales-bibliograficos/SKILL.md`](../../ajustes-editoriales-bibliograficos/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
