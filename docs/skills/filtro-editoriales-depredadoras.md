# Filtro De Editoriales Depredadoras

Úsalo como filtro auxiliar antes de buscar, descargar, citar o validar fuentes académicas, cuando sea necesario evitar revistas, editoriales, congresos, plataformas o sitios clonados potencialmente depredadores, espurios o de reputación dudosa. Aplica especialmente en búsquedas bibliográficas APA 7, IEEE, revisión de bibliografía, selección de revistas, verificación de DOI, acceso abierto, indexación real, Scopus/WoS/DOAJ/SciELO/Redalyc/Latindex y evaluación de fuentes de América Latina, el Caribe e Iberoamérica.

## Ejemplo de uso

```text
Usa $filtro-editoriales-depredadoras para verificar si estas fuentes, revistas o editoriales son confiables antes de citarlas.
```

## Guía operativa

Los generadores de informes y perfiles exigen `--overwrite` para reemplazar salidas existentes, nunca entradas. Requieren `editor-en-jefe/scripts/archivos_seguros.py`, también en ejecución directa. Consultar [protección y límites de escritura](../../editor-en-jefe/references/portabilidad.md#protección-de-informes).

### Objetivo

Este skill actúa como una barrera de calidad antes de descargar, citar o aceptar una fuente. Su función es detectar señales de revista, editorial, congreso, plataforma o sitio clonado potencialmente depredador, sin convertir una lista de alerta en una acusación automática.

### Reglas de decisión

- En la selección bibliográfica ordinaria, exige un DOI verificable que corresponda al recurso exacto y acceso a su texto completo antes de admitirlo. Excluye los recursos sin DOI, con DOI ajeno o cuya correspondencia no se pueda verificar. Si una consulta falla temporalmente, registra el DOI como no verificado y mantén la fuente fuera de la selección hasta resolver la incidencia.
- Emite un dictamen editorial independiente sobre la revista, editorial, congreso o plataforma. En la selección ordinaria, la falta de DOI o de acceso al texto completo determina la inadmisibilidad del recurso. Sustenta el dictamen editorial en su propia evidencia.
- Cuando el encargo solo evalúe una revista, editorial o congreso, o un protocolo de revisión delegue únicamente la procedencia, emite el dictamen editorial e indica que la admisibilidad del recurso no aplica al alcance del filtro.
- En revisiones sistemáticas, comunica el dictamen de procedencia y los resultados de las comprobaciones solicitadas a la skill responsable. Aplica únicamente los criterios que indique el protocolo para el control delegado. La decisión de inclusión y sus efectos sobre el corpus corresponden al equipo de revisión.

### Cuándo activarlo

Actívalo dentro de:

- `$gestor-referencias-academicas`
- `$revisor-citas-consistencia-bibliografica`
- `$ajustes-editoriales-bibliograficos`
- `$editor-en-jefe`

En revisiones sistemáticas, seguir el alcance indicado por [PRISMA](../../revision-sistematica-prisma/SKILL.md) o por la [coordinación Kitchenham](../../revision-sistematica-kitchenham/references/coordinacion-skills.md).

También úsalo cuando el usuario pregunte si una revista, editorial, congreso o fuente es confiable.

### Flujo de verificación

1. Identifica el recurso exacto y la entidad que lo publica. Registra DOI, URL e ISSN o eISSN cuando corresponda.
2. En la selección ordinaria, resuelve y coteja el DOI, comprueba el acceso al texto completo y documenta el motivo de cualquier exclusión. En una revisión sistemática, comprueba solo los elementos delegados por el protocolo y entrega la evidencia al responsable del cribado.
3. Contrasta entidad, dominio oficial, ISSN y período de cobertura con los registros de los índices que la entidad declara. Revisa las políticas públicas de revisión por pares, costos, identificación del comité y preservación.
4. Consulta, si aporta evidencia, la lista local o su script. Trata las coincidencias, incluidos los alias exactos, como alertas que requieren corroboración. Aplica los [criterios de verificación](../../filtro-editoriales-depredadoras/references/criterios-verificacion.md).
5. Registra cada comprobación con fecha, enlace y resultado. Emite los dictámenes aplicables y la decisión de uso o, cuando corresponda, remite el hallazgo al responsable del cribado.

### Dictamen editorial

| Dictamen | Evidencia | Decisión |
| --- | --- | --- |
| Verde | Identidad corroborada, prácticas transparentes y ausencia de alertas corroboradas. | Usar si el recurso cumple los requisitos de admisibilidad. |
| Amarillo | Alertas sin resolver, políticas incompletas, cobertura interrumpida o afirmaciones de indexación sin confirmar. | Priorizar alternativas. Usar solo si el recurso es admisible e imprescindible, con una nota de cautela. |
| Rojo | Evidencia verificable de suplantación, prácticas engañosas, indexación falsa u otra falta grave atribuible a la entidad evaluada. | Descartar y buscar una alternativa. |
| Sin dictamen | Evidencia insuficiente para evaluar la entidad o evaluación fuera del alcance. | Registrar el motivo. Si la evaluación editorial es necesaria para usar el recurso, mantenerlo fuera de la selección hasta completarla. |

### Salida esperada

Cuando audites una fuente, entrega:

- **Admisibilidad del recurso.** Indica admisible, excluido o no aplica, con el DOI, el resultado del cotejo y el estado del acceso al texto completo.
- **Dictamen editorial.** Indica verde, amarillo, rojo o sin dictamen, identifica la entidad evaluada y justifica el resultado con los hallazgos corroborados y las limitaciones.
- **Evidencia.** Registra fecha, URL consultada, identificadores pertinentes, resultado de cada comprobación y período de cobertura cuando aplique.
- **Decisión de uso.** Indica si se puede usar, usar con cautela, mantener fuera de la selección o reemplazar. Propón una alternativa de búsqueda si se descarta.

### Validación final

Antes de cerrar:

- en selección ordinaria, las fuentes con dictamen rojo quedaron fuera de la selección
- en selección ordinaria, las fuentes amarillas quedaron justificadas o reemplazadas
- en selección ordinaria, toda fuente usada tiene DOI cotejado y texto completo accesible
- en una revisión sistemática, el informe entrega hallazgos ajustados al protocolo y deja el cierre de la elegibilidad al equipo de revisión
- cada motivo de exclusión y cada alerta editorial tienen evidencia en el informe
- la clasificación de revistas regionales de acceso abierto se apoya en los mismos criterios de evidencia

### Referencias de apoyo

- Para criterios y fuentes de verificación: lee [references/criterios-verificacion.md](../../filtro-editoriales-depredadoras/references/criterios-verificacion.md).
- Para la lista local resumida del proyecto: lee [references/lista-alerta-local.md](../../filtro-editoriales-depredadoras/references/lista-alerta-local.md).
- Para coincidencias rápidas por nombre: usa [scripts/check_editorial_risk.py](../../filtro-editoriales-depredadoras/scripts/check_editorial_risk.py).

### Consulta de la lista local

Desde la raíz del repositorio:

```text
python3 filtro-editoriales-depredadoras/scripts/check_editorial_risk.py "Nombre de la revista"
python3 filtro-editoriales-depredadoras/scripts/check_editorial_risk.py --file fuentes.csv --out riesgo.md --json-out riesgo.json
```

Para lotes, usa un TXT con una consulta por línea o un CSV sin encabezado con el nombre en la primera columna. En CSV, encierra entre comillas dobles los nombres que contengan comas. Los informes del script registran coincidencias de la lista local. Completa el dictamen editorial con la evidencia descrita en la guía.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/check_editorial_risk.py`](../../filtro-editoriales-depredadoras/scripts/check_editorial_risk.py) | Check journal/publisher names against the local editorial-risk watchlist. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/criterios-verificacion.md`](../../filtro-editoriales-depredadoras/references/criterios-verificacion.md) | Criterios de verificación editorial |
| [`references/lista-alerta-local.md`](../../filtro-editoriales-depredadoras/references/lista-alerta-local.md) | Lista local de alerta editorial |
| [`references/watchlist.json`](../../filtro-editoriales-depredadoras/references/watchlist.json) | Datos estructurados o ejemplo: Watchlist. |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_coincidencias.py`](../../filtro-editoriales-depredadoras/tests/test_coincidencias.py) | Recurso auxiliar: Test coincidencias. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../filtro-editoriales-depredadoras/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`filtro-editoriales-depredadoras/SKILL.md`](../../filtro-editoriales-depredadoras/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
