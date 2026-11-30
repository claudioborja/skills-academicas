# Auditor Artículo IMRyD

Extrae secciones, fragmentos y señales mecánicas de artículos IMRyD para orientar una revisión científica. Usar para elaborar un inventario estructural y una lista de comprobación previa al envío; sus herramientas automatizadas no prueban la coherencia entre objetivo, método y resultados ni la suficiencia de la evidencia.

## Ejemplo de uso

```text
Usa $auditor-articulo-imryd para revisar la estructura de mi artículo según las instrucciones de la revista que adjunto e indicar qué queda pendiente.

También puedes hacer el mismo pedido a $editor-en-jefe.
```

## Guía operativa

### Ejecución multiplataforma

Consultar [la guía común de ejecución](../../editor-en-jefe/references/portabilidad.md) para elegir intérprete y preparar dependencias.

### Objetivo

Usa esta auditoría para obtener un panorama estructural del artículo antes de redactarlo, reorganizarlo o enviarlo.

### Herramientas automatizadas

```text
python3 editor-en-jefe/scripts/ejecutar.py auditor-articulo-imryd/scripts/auditar_imryd.py articulo.md --out imryd.md --json-out imryd.json
python3 editor-en-jefe/scripts/ejecutar.py auditor-articulo-imryd/scripts/matriz_objetivo_metodo_resultados.py articulo.md --out matriz.md --json-out matriz.json
python3 editor-en-jefe/scripts/ejecutar.py auditor-articulo-imryd/scripts/check_envio_revista.py articulo.md --out envio.md --json-out envio.json
```

### Uso

Si se conocen los requisitos de la revista, añadir `--perfil revista.json` a la comprobación de envío. Preparar el perfil a partir de las instrucciones editoriales. Informar cuáles son las comprobaciones pendientes e indicar el máximo de palabras del resumen si la revista lo especifica. [Formato del perfil](../../auditor-articulo-imryd/references/perfil-revista.md).

Las expresiones regulares localizan encabezados y palabras. La evaluación de relaciones científicas requiere leer el texto. El aviso «No detectado» indica que la búsqueda no encontró coincidencias. Para confirmar una ausencia, comprueba el pasaje pertinente. Revisa los pasajes antes de concluir que hay desalineación, evidencia insuficiente o condiciones para enviar el artículo. La matriz reúne coincidencias posibles. Su sentido requiere revisión.

Ejecuta la auditoría después de `$preprocesador-documentos`. Usa el informe para orientar `$redaccion-articulo-cientifico-imryd` y localizar las secciones que requieren atención sin volver a leer el artículo completo cuando no sea necesario.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/auditar_imryd.py`](../../auditor-articulo-imryd/scripts/auditar_imryd.py) | Recurso auxiliar: Auditar imryd. |
| [`scripts/check_envio_revista.py`](../../auditor-articulo-imryd/scripts/check_envio_revista.py) | Recurso auxiliar: Check envio revista. |
| [`scripts/matriz_objetivo_metodo_resultados.py`](../../auditor-articulo-imryd/scripts/matriz_objetivo_metodo_resultados.py) | Recurso auxiliar: Matriz objetivo metodo resultados. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/criterios.md`](../../auditor-articulo-imryd/references/criterios.md) | Criterios IMRyD |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../auditor-articulo-imryd/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`auditor-articulo-imryd/SKILL.md`](../../auditor-articulo-imryd/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
