# Filtro De Editoriales Depredadoras

Úsalo como filtro auxiliar antes de buscar, descargar, citar o validar fuentes académicas, cuando sea necesario evitar revistas, editoriales, congresos, plataformas o sitios clonados potencialmente depredadores, espurios o de reputación dudosa. Aplica especialmente en búsquedas bibliográficas APA 7, IEEE, revisión de bibliografía, selección de revistas, verificación de DOI, acceso abierto, indexación real, Scopus/WoS/DOAJ/SciELO/Redalyc/Latindex y evaluación de fuentes de América Latina, el Caribe e Iberoamérica.

## Ejemplo de uso

```text
Usa $filtro-editoriales-depredadoras para verificar si estas fuentes, revistas o editoriales son confiables antes de citarlas.
```

## Guía operativa

Los generadores de informes y perfiles exigen `--overwrite` para reemplazar salidas existentes, nunca entradas. Requieren `editor-en-jefe/scripts/archivos_seguros.py`, también en ejecución directa. Consultar [protección y límites de escritura](../../editor-en-jefe/references/portabilidad.md#protección-de-informes).

### Objetivo

Esta skill ayuda a evaluar una fuente antes de descargarla, citarla o aceptarla. Detecta señales de prácticas potencialmente depredadoras en revistas, editoriales, congresos, plataformas y sitios clonados. Una alerta por sí sola es insuficiente para acusar a una publicación.

### Regla central

Antes de usar una fuente, comprueba tres aspectos:

1. DOI verificable y texto completo accesible.
2. Reputación editorial de la revista, editorial o plataforma.
3. Coherencia entre sitio oficial, ISSN, indexación, política editorial, revisión por pares, APC, preservación y comité editorial.

Si la fuente no tiene DOI verificable o texto completo accesible, o recibe una clasificación roja por su reputación editorial, no la descargues ni la cites a menos que el usuario lo indique expresamente.

### Cuándo activarlo

Actívala como parte de:

- `$gestor-referencias-academicas`
- `$revisor-citas-consistencia-bibliografica`
- `$ajustes-editoriales-bibliograficos`
- `$editor-en-jefe`

También úsalo cuando el usuario pregunte si una revista, editorial, congreso o fuente es confiable.

### Flujo de verificación

1. Identifica el nombre exacto de la revista, editorial, congreso o plataforma.
2. Extrae ISSN, eISSN, DOI, URL oficial, editorial, país y base donde aparece.
3. Ejecuta si conviene el script local:
   `python skills/filtro-editoriales-depredadoras/scripts/check_editorial_risk.py "<nombre>"`
4. Revisa coincidencias en la lista local de alerta.
5. Verifica directamente, cuando sea posible, en fuentes externas confiables:
   DOAJ, SciELO, Redalyc, Latindex Catálogo 2.0, Scopus Sources, Web of Science Master Journal List, COPE/OASPA y sitio oficial de la revista.
6. Evalúa señales de riesgo mediante `references/criterios-verificacion.md`.
7. Clasifica la fuente como verde, amarillo o rojo.
8. Usa fuentes verdes. Usa fuentes amarillas solo si son imprescindibles y con nota de cautela. Descarta fuentes rojas.

### Clasificación

#### Verde

Puede usarse si además cumple DOI y acceso completo.

- Indexación verificable en bases reconocidas.
- DOI resuelve correctamente y coincide con título, revista y editorial.
- Sitio oficial claro, HTTPS, ISSN verificable y políticas editoriales completas.
- Revisión por pares descrita, comité editorial trazable, APC transparente.

#### Amarillo

No usar como primera opción. Requiere verificación adicional.

- Revista descontinuada en Scopus o con historial editorial irregular.
- Indexación declarada pero no confirmada directamente.
- APC, revisión por pares, comité editorial o preservación poco claros.
- Sitio regional legítimo pero con información incompleta.
- Nombre parecido a una revista legítima o riesgo de sitio clonado.

#### Rojo

Descartar antes de descargar o citar.

- Aparece en una lista de alerta reconocida o en la lista local del proyecto con estado rojo.
- Tiene caso legal, sanción, sentencia o historial documentado de prácticas engañosas.
- Usa métricas falsas, indexación falsa, revisión por pares garantizada o aceptación acelerada.
- El sitio suplanta una revista legítima o no corresponde al ISSN oficial.
- La fuente no tiene DOI verificable o no permite acceso completo.

### Salida esperada

Cuando audites una fuente, entrega:

- clasificación: verde, amarillo o rojo
- evidencia consultada
- decisión: usar, usar con cautela, reemplazar o descartar
- motivo breve
- alternativa de búsqueda si se descarta

### Validación final

Antes de cerrar:

- no se citó ninguna fuente roja
- las fuentes amarillas quedaron justificadas o reemplazadas
- toda fuente usada tiene DOI verificable y texto completo accesible
- no se confundió revista regional de acceso abierto legítimo con publicación depredadora
- no se acusó una editorial o revista sin evidencia documental

### Referencias de apoyo

- Para criterios y fuentes de verificación: lee [references/criterios-verificacion.md](../../filtro-editoriales-depredadoras/references/criterios-verificacion.md).
- Para la lista local resumida del proyecto: lee [references/lista-alerta-local.md](../../filtro-editoriales-depredadoras/references/lista-alerta-local.md).
- Para coincidencias rápidas por nombre: usa [scripts/check_editorial_risk.py](../../filtro-editoriales-depredadoras/scripts/check_editorial_risk.py).
- Para revisar lotes de revistas/editoriales/congresos: usa `scripts/check_editorial_risk.py --file fuentes.txt --out riesgo.md --json-out riesgo.json`.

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
