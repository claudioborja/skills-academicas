# Gestor de código técnico editorial

Presenta y revisa listados de código, salidas de consola y fragmentos técnicos para libros, manuales y documentación de software. Úsalo cuando el código sea parte legible de la obra; no para desarrollar ni validar el software.

## Ejemplo de uso

```text
Usa $gestor-codigo-tecnico-editorial para preparar y revisar los listados de código de este manuscrito técnico.
```

## Guía operativa

### Objetivo

Presentar el código que el lector necesita para comprender una obra técnica mediante listados legibles, trazables y exportables. Conservar su significado y no describirlo como ejecutado si no hay evidencia de ejecución.

### Decisiones editoriales

Antes de dar formato, acordar con el autor o el perfil editorial qué fragmentos se publicarán, a quién se dirigen y qué lenguaje, versión o entorno requieren. Precisar también si cada bloque es código ejecutable, pseudocódigo, configuración, salida de consola o transcripción. Elegir fragmentos breves que expliquen una decisión. Cuando haga falta, conservar los archivos completos, el repositorio y los datos de prueba como material complementario.

Cada listado publicable debe llevar numeración y título con función, por ejemplo `Listado 3.2. Validación de entrada del formulario.`. Introducirlo en el texto, explicarlo después y usar referencias cruzadas al número, no expresiones vagas como “el código anterior”. No convertir instrucciones para redactar o depurar en contenido publicable.

Conservar literalmente la sintaxis, la indentación, los símbolos, comandos, rutas, variables, mensajes y bloques de salida, salvo que se autorice una corrección documentada. Distinguir visualmente el código de la terminal, la configuración, el pseudocódigo, los errores y los resultados. No inventar salidas, rendimiento, compatibilidad, licencias ni resultados de ejecución.

### Presentación

- Usar fuente monoespaciada, sangría estable, contraste suficiente y ajuste de línea solo si el perfil lo permite; no partir tokens, URLs, comandos o líneas de configuración de forma engañosa.
- Identificar el lenguaje en Markdown (` ```python `, ` ```bash `, ` ```json `) y distinguir el texto de salida del comando que lo generó.
- Numerar líneas únicamente si el análisis se refiere a líneas concretas; evitarlo en listados breves. Mantener la misma convención en toda la obra.
- Para fragmentos largos, extraer una porción autosuficiente, marcar con una elipsis editorial solo una omisión real y describir dónde está la versión completa. No ocultar condiciones que cambien el sentido del ejemplo.
- Atribuir código ajeno, comprobar licencia cuando se reproduzca de forma sustancial y no confundir código generado, adaptado o propio.

### Ejecución Python obligatoria

Realizar con Python todos los controles, la generación y la exportación de esta skill. Si un script requiere paquetes, debe incluir un `requirements-lock.txt` local. En el primer uso, el lanzador instala esas dependencias en `gestor-codigo-tecnico-editorial/.runtime/<sistema-arquitectura-python>/`. No reutiliza los paquetes del Python del equipo ni cambia este flujo por LibreOffice.

La distribución incluye intérpretes completos para Linux x64, Windows x64, macOS Intel y macOS Apple Silicon en `runtime/python/`. Si está presente el de la plataforma actual, se usa para crear el entorno aislado. No copiar un único intérprete o `.runtime` entre sistemas: cada binario debe corresponder a su sistema y arquitectura. Para renovar los cuatro intérpretes y su manifiesto SHA-256, ejecutar `scripts/preparar_interpretes_portables.py` desde una máquina con red.

En un equipo sin Python ni Internet, usar el lanzador nativo de la skill: `./ejecutar.sh generar-listado ...` en Linux/macOS o `./ejecutar.ps1 generar-listado ...` en Windows. Los paquetes requeridos se entregan como ruedas offline en `runtime/python/wheels/`.

No usar LibreOffice. Para compatibilidad visual, validar la estructura mediante OOXML y reservar la inspección final del DOCX para Microsoft Word u otro motor autorizado expresamente.

### DOCX para fragmentos breves

Si se solicita un listado Word breve, generar un DOCX nativo con `python-docx`; no usar LibreOffice, renderizado de oficina ni una conversión de documento completo. El lanzador detecta el lock de esta herramienta y prepara el entorno Python en el primer uso. La instalación inicial puede descargar solo las ruedas declaradas por esta skill, pero las ejecuciones posteriores solo generan el archivo.

```text
python skills/editor-en-jefe/scripts/ejecutar.py gestor-codigo-tecnico-editorial/scripts/generar_listado_docx.py "ejemplos/validar_nombre.py" --out "entregables/listado-1-1.docx" --titulo "Listado 1.1. Validación de un nombre." --lenguaje Python
```

El archivo de entrada se conserva literalmente y el código queda como texto editable monoespaciado. Para un manuscrito completo o una revisión visual de maquetación, usar el flujo de `$maquetacion-academica-preentrega`; no aplicarlo a un fragmento aislado salvo que el usuario lo pida.

### Flujo y controles

Usar `$preprocesador-documentos` para preservar bloques de código al extraer material. Activar `$gestor-tablas-figuras-pies` si el perfil trata los listados como recursos numerados junto a tablas y figuras. Para la exportación, entregar a `$maquetacion-academica-preentrega` la decisión de conservar los listados como bloques monoespaciados; su limpieza general de Markdown no autoriza convertir código significativo en prosa ni eliminarlo.

Ejecutar este control sobre el manuscrito Markdown antes de exportar cuando contenga listados:

```text
python skills/editor-en-jefe/scripts/ejecutar.py gestor-codigo-tecnico-editorial/scripts/auditar_listados_codigo.py manuscrito.md --out auditoria-listados.md --json-out auditoria-listados.json
```

El auditor detecta bloques sin lenguaje, título editorial, cierre o con marcadores de trabajo. Es una señal mecánica: no verifica compilación, seguridad, exactitud técnica, licencia ni compatibilidad. Resolver cada hallazgo en el manuscrito o justificarlo en el registro editorial.

Leer [references/criterios-listados.md](../../gestor-codigo-tecnico-editorial/references/criterios-listados.md) para decidir cuándo publicar código completo, fragmentos, pseudocódigo, configuración o salidas.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/archivos_seguros.py`](../../gestor-codigo-tecnico-editorial/scripts/archivos_seguros.py) | Publicar el DOCX sin sobrescrituras implícitas ni salidas peligrosas. |
| [`scripts/auditar_listados_codigo.py`](../../gestor-codigo-tecnico-editorial/scripts/auditar_listados_codigo.py) | Audita señales editoriales básicas de bloques de código Markdown. |
| [`scripts/generar_listado_docx.py`](../../gestor-codigo-tecnico-editorial/scripts/generar_listado_docx.py) | Generar un listado DOCX nativo y breve sin depender de LibreOffice. |
| [`scripts/requirements-lock.txt`](../../gestor-codigo-tecnico-editorial/scripts/requirements-lock.txt) | Dependencias Python fijadas para esta herramienta. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/criterios-listados.md`](../../gestor-codigo-tecnico-editorial/references/criterios-listados.md) | Criterios para listados de código |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_auditar_listados_codigo.py`](../../gestor-codigo-tecnico-editorial/tests/test_auditar_listados_codigo.py) | Recurso auxiliar: Test auditar listados codigo. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../gestor-codigo-tecnico-editorial/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`gestor-codigo-tecnico-editorial/SKILL.md`](../../gestor-codigo-tecnico-editorial/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
