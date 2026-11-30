---
name: ajustes-editoriales-bibliograficos
description: Úsalo cuando el usuario necesite aplicar reglas editoriales o institucionales adicionales sobre citas y bibliografía, más estrictas o diferentes de la norma base, por ejemplo prohibir referencias sin fecha, exigir tipos de fuente concretos, vetar ciertas clases de documentos o adaptar el manuscrito a criterios de un editor, revista o universidad.
---

# Ajustes Editoriales Bibliográficos

## Objetivo

Este skill aplica una capa editorial sobre la norma bibliográfica base. No sustituye APA, IEEE u otra norma: las filtra y ajusta según exigencias concretas del proyecto, del editor o de la institución.

## Cuándo usarlo

Actívalo cuando:

- el editor imponga reglas más estrictas que la norma
- la revista o universidad tenga restricciones adicionales
- haya que prohibir referencias sin fecha, sin DOI o sin texto completo
- el usuario necesite adaptar bibliografía ya hecha a políticas editoriales específicas

## Regla central

Registrar las restricciones en el perfil existente del proyecto según `../editor-en-jefe/references/perfiles-editoriales.md`. No duplicar ni endurecer por defecto los criterios de un protocolo metodológico activo.

Primero identifica la norma bibliográfica base. Después aplica la política editorial adicional sin confundir ambos niveles.

## Tipos de ajustes editoriales frecuentes

- prohibir `(s.f.)`, `(n.d.)` o referencias sin año verificable
- exigir solo fuentes con texto completo consultado
- exigir verificación con `$filtro-editoriales-depredadoras` antes de aceptar revistas, editoriales, congresos o plataformas
- excluir revistas, editoriales, congresos o sitios clonados clasificados en rojo
- excluir blogs, páginas institucionales débiles o documentos sin arbitraje
- exigir bibliografía reciente salvo fuentes fundacionales justificadas
- restringir idiomas o tipos documentales

## Flujo de trabajo

1. Identifica la norma bibliográfica base.
2. Lista las reglas editoriales adicionales.
3. Revisa el manuscrito y la bibliografía bajo esas reglas. Reutiliza el informe del [filtro editorial](../filtro-editoriales-depredadoras/SKILL.md) y solicita solo las comprobaciones pendientes.
4. Registra por separado el incumplimiento de DOI o acceso, el dictamen editorial y los errores de formato. Conserva la evidencia y la fecha de verificación.
5. Corrige, sustituye o elimina entradas según el alcance autorizado. Si un requisito modifica la elegibilidad de un corpus sujeto a protocolo, remite el conflicto al responsable de la revisión para documentar la enmienda.

## Salida esperada

- lista de reglas editoriales aplicadas
- referencias y citas corregidas
- observaciones sobre conflictos entre norma y política editorial
- lista de fuentes descartadas por criterio editorial

## Validación final

- la norma base sigue reconocible
- las reglas editoriales adicionales quedaron cumplidas
- no se mezclan justificaciones normativas con decisiones editoriales
- el manuscrito final responde al estándar real de entrega

## Referencias de apoyo

- Para distinguir norma y política editorial: lee [references/norma-vs-politica-editorial.md](references/norma-vs-politica-editorial.md).
