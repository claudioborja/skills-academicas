# Auditor Documental Académico

Inventaria y audita mecánicamente documentos académicos o editoriales para reducir la lectura manual: estructura, encabezados, extensión por sección, tablas, figuras, citas, bibliografía, terminología, anexos y lista de comprobación de preentrega. Usar cuando Codex necesite preparar informes compactos para editor-en-jefe, convertidor-tesis-a-libro, redaccion-articulo-cientifico-imryd, gestor-tablas-figuras-pies, normalizador-terminologia-glosario o maquetacion-academica-preentrega.

## Ejemplo de uso

```text
Usa $auditor-documental-academico para inventariar estructura, tablas, figuras, terminología y preentrega.
```

## Guía operativa

### Ejecución multiplataforma

Consultar [la guía común de ejecución](../../editor-en-jefe/references/portabilidad.md) para elegir intérprete y preparar dependencias.

### Objetivo

Genera inventarios breves que permitan decidir qué corregir, reorganizar o revisar sin tener que recorrer primero todo el manuscrito.

### Herramientas automatizadas

```text
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/inventariar_documento.py manuscrito.md --out inventario.md --json-out inventario.json
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/inventariar_tablas_figuras.py manuscrito.md --out visual.md --json-out visual.json
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/auditar_terminologia.py manuscrito.md --terms "aprendizaje automático" "machine learning" --out terminos.md --json-out terminos.json
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/check_preentrega.py manuscrito.md --out preentrega.md --json-out preentrega.json
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/check_preentrega.py manuscrito.md --estructura indice-autorizado.md --out preentrega.md --json-out preentrega.json
python skills/editor-en-jefe/scripts/ejecutar.py auditor-documental-academico/scripts/analizar_repeticiones.py manuscrito.md --out repeticiones.md --json-out repeticiones.json
```

### Uso

Los reportes ofrecen inventarios y alertas heurísticas. La exhaustividad, el respaldo de las afirmaciones y la calidad editorial requieren revisión. Comprueba los hallazgos en las secciones pertinentes. Que una búsqueda no encuentre coincidencias no demuestra que algo falte.

Ejecuta estas herramientas después de `$preprocesador-documentos`, cuando el archivo esté en Markdown o texto plano. Usa los informes para decidir si hace falta revisar tablas y figuras, terminología, preentrega, coherencia o redacción.

En libros, si hay un índice autorizado en Markdown, pásalo con `--estructura`. El control señala encabezados imprevistos, rótulos operativos que llegaron al manuscrito, casillas, cercas de código, marcas de trabajo, saltos de nivel y títulos duplicados. Revisa cada alerta antes de corregir: por sí sola no determina que un subtítulo legítimo deba eliminarse.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/analizar_repeticiones.py`](../../auditor-documental-academico/scripts/analizar_repeticiones.py) | Recurso auxiliar: Analizar repeticiones. |
| [`scripts/auditar_terminologia.py`](../../auditor-documental-academico/scripts/auditar_terminologia.py) | Recurso auxiliar: Auditar terminologia. |
| [`scripts/check_preentrega.py`](../../auditor-documental-academico/scripts/check_preentrega.py) | Recurso auxiliar: Check preentrega. |
| [`scripts/inventariar_documento.py`](../../auditor-documental-academico/scripts/inventariar_documento.py) | Recurso auxiliar: Inventariar documento. |
| [`scripts/inventariar_tablas_figuras.py`](../../auditor-documental-academico/scripts/inventariar_tablas_figuras.py) | Recurso auxiliar: Inventariar tablas figuras. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/criterios.md`](../../auditor-documental-academico/references/criterios.md) | Criterios |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_preentrega.py`](../../auditor-documental-academico/tests/test_preentrega.py) | Recurso auxiliar: Test preentrega. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../auditor-documental-academico/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`auditor-documental-academico/SKILL.md`](../../auditor-documental-academico/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
