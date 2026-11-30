# Automatizador Referencias

Automatiza tareas mecánicas relacionadas con citas, DOI, bibliografía y fuentes descargadas para reducir el consumo de tokens. Usar cuando Codex necesite auditar citas APA o IEEE frente a la bibliografía, detectar DOI faltantes o repetidos, consultar metadatos DOI en Crossref, inventariar archivos PDF, HTML o Markdown de referencias, normalizar entradas bibliográficas preliminares o preparar insumos para gestor-referencias-academicas, revisor-citas-consistencia-bibliografica, filtro-editoriales-depredadoras y editor-en-jefe.

## Ejemplo de uso

```text
Usa $automatizador-referencias para auditar citas, DOI, bibliografía y fuentes descargadas.
```

## Guía operativa

Los generadores de informes y perfiles exigen `--overwrite` para reemplazar salidas existentes, nunca entradas. Requieren `editor-en-jefe/scripts/archivos_seguros.py`, también en ejecución directa. Consultar [protección y límites de escritura](../../editor-en-jefe/references/portabilidad.md#protección-de-informes).

### Ejecución multiplataforma

Consultar [la guía común de ejecución](../../editor-en-jefe/references/portabilidad.md) para elegir intérprete y preparar dependencias.

### Objetivo

Usa los scripts para resolver tareas repetibles de gestión bibliográfica: localizar citas, separar la bibliografía, extraer DOI, consultar metadatos, inventariar fuentes y generar informes breves.

### Regla Central

No inventes metadatos. Si no puedes verificar el DOI, año, autoría, revista, volumen, número o páginas, marca el dato como `pendiente` y deriva la decisión a la skill bibliográfica especializada.

### Herramientas automatizadas

#### DOI A Referencia

```text
python skills/editor-en-jefe/scripts/ejecutar.py automatizador-referencias/scripts/doi_a_referencia.py 10.xxxx/xxxxx --style apa --out refs.md --json-out refs.json
```

Acepta uno o varios DOI. Consulta Crossref si hay red; si falla, conserva el DOI y marca metadatos pendientes.

Los resultados son preliminares tanto en APA como en IEEE. En IEEE se generan borradores para artículos de revista. Otros tipos de fuente y los registros sin datos esenciales quedan pendientes, sin forzarlos a una plantilla inadecuada. Comprueba la abreviatura oficial, la versión o fecha, el mes, la autoría y los localizadores. La etiqueta `borrador` indica que la referencia aún requiere revisión de la norma. La etiqueta `pendiente` indica que faltan datos o que debes elegir el modelo correspondiente. No uses el año en que se depositó el DOI como año de publicación.

#### Auditoría De Citas Y Bibliografía

```text
python skills/editor-en-jefe/scripts/ejecutar.py automatizador-referencias/scripts/auditar_citas_bibliografia.py manuscrito.md --out auditoria.md --json-out auditoria.json
```

Localiza citas numéricas y posibles citas APA, referencias finales, DOI, citas sin entrada bibliográfica y referencias que no aparecen citadas.

Para una obra completa IEEE añadir `--style ieee --strict`: reconoce localizadores, alerta de rangos comprimidos, orden incorrecto y números duplicados; devuelve 1 si hay errores mecánicos. Sin `--strict` conserva salida 0 para generar informes. No renumera ni borra fuentes. Requiere sección explícita Referencias/References/Bibliografía; si falta, avisa y no infiere bibliografía de citas del cuerpo. Fragmentos, expresiones matemáticas y encabezados no estándar requieren revisión. Siempre informa alcance parcial.

#### Inventario De Fuentes

```text
python skills/editor-en-jefe/scripts/ejecutar.py automatizador-referencias/scripts/inventario_fuentes.py referencias-descargadas --recursive --out fuentes.md --json-out fuentes.json
```

Enumera los archivos fuente e informa su tamaño, extensión, DOI probable y decisión preliminar.

#### Normalizar Referencias

```text
python skills/editor-en-jefe/scripts/ejecutar.py automatizador-referencias/scripts/normalizar_referencias.py bibliografia.md --out normalizadas.md --json-out normalizadas.json
```

Normaliza espacios y detecta el estilo probable, los DOI y los duplicados exactos.

Para detectar duplicados, compara el DOI normalizado o el texto una vez retirado el número inicial. El resultado es una alerta para revisar. No elimina entradas ni determina si dos versiones son equivalentes.

### Salida Esperada

Usar los reportes como insumo para `$gestor-referencias-academicas` o `$revisor-citas-consistencia-bibliografica`. El agente debe leer primero advertencias, faltantes y tablas compactas, no la bibliografía completa.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/auditar_citas_bibliografia.py`](../../automatizador-referencias/scripts/auditar_citas_bibliografia.py) | Recurso auxiliar: Auditar citas bibliografia. |
| [`scripts/doi_a_referencia.py`](../../automatizador-referencias/scripts/doi_a_referencia.py) | Recurso auxiliar: Doi a referencia. |
| [`scripts/inventario_fuentes.py`](../../automatizador-referencias/scripts/inventario_fuentes.py) | Recurso auxiliar: Inventario fuentes. |
| [`scripts/normalizar_referencias.py`](../../automatizador-referencias/scripts/normalizar_referencias.py) | Recurso auxiliar: Normalizar referencias. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/criterios.md`](../../automatizador-referencias/references/criterios.md) | Criterios |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_duplicados.py`](../../automatizador-referencias/tests/test_duplicados.py) | Recurso auxiliar: Test duplicados. |
| [`tests/test_ieee.py`](../../automatizador-referencias/tests/test_ieee.py) | Recurso auxiliar: Test ieee. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../automatizador-referencias/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`automatizador-referencias/SKILL.md`](../../automatizador-referencias/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
