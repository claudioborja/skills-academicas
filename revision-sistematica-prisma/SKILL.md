---
name: revision-sistematica-prisma
description: Planifica, documenta, audita y redacta revisiones sistemáticas y metaanálisis con PRISMA 2020, PRISMA-P y PRISMA-S, seleccionando extensiones oficiales cuando corresponda. Usar para protocolos, búsquedas reproducibles, cribado, diagramas de flujo, matrices de cumplimiento, síntesis y reporte transparente; no usar como sustituto de un método de conducción disciplinar ni para revisiones Kitchenham.
---

# Revisión Sistemática PRISMA

## Autoridad y límite metodológico

Tratar PRISMA como guía de **reporte transparente y completo**, no como certificado de calidad ni método autosuficiente para conducir una revisión. Antes de actuar, distinguir:

- guía de reporte: PRISMA 2020 y extensiones aplicables;
- protocolo: PRISMA-P para documentarlo, más el método de conducción elegido;
- búsqueda: PRISMA-S para reportarla, más técnicas de recuperación de información;
- conducción: manual o estándar disciplinar declarado por el proyecto;
- evaluación: herramientas de riesgo de sesgo y certeza adecuadas a los diseños;
- síntesis: método narrativo, cualitativo o cuantitativo compatible con los datos.

No afirmar “se realizó la revisión según PRISMA” si PRISMA es la única base metodológica. Preferir “se reportó conforme a PRISMA 2020” y nombrar por separado el método de conducción.

Leer [fuentes oficiales](references/fuentes-oficiales.md) antes de citar PRISMA o elegir documentos. No copiar una lista obsoleta de PRISMA 2009 cuando corresponde PRISMA 2020.

## Enrutamiento

1. Confirmar el tipo de producto: protocolo, revisión sistemática, revisión actualizada, revisión viva, metaanálisis o revisión de alcance.
2. Consultar [selección de guía y extensiones](references/seleccion-guia-extension.md).
3. Si es una revisión de alcance, usar PRISMA-ScR y respetar el método de conducción declarado. Si ese método es JBI, coordinar con [`$revision-alcance-jbi`](../revision-alcance-jbi/SKILL.md).
4. Si es una revisión de ingeniería de software regida por Kitchenham, usar `$revision-sistematica-kitchenham`. No combinar autoridades salvo exigencia explícita y documentada del usuario, revista o institución.
5. Si el método declarado es Cochrane para efectos de intervenciones en salud, coordinar la conducción con [`$revision-sistematica-cochrane`](../revision-sistematica-cochrane/SKILL.md) y aplicar PRISMA 2020 al reporte.
6. Si el método declarado es Campbell para efectos de intervenciones sociales, coordinar con [`$revision-sistematica-campbell`](../revision-sistematica-campbell/SKILL.md) y aplicar la guía PRISMA que corresponda.
7. Si el protocolo declara CEE para una revisión o mapa ambiental, transferir a [`$sintesis-evidencia-ambiental-cee`](../sintesis-evidencia-ambiental-cee/SKILL.md) para aplicar CEE y ROSES. Si también se declara un requisito PRISMA, documentarlo aparte.
8. Si el protocolo declara el manual Cochrane–Campbell para una síntesis cualitativa, transferir a [`$sintesis-evidencia-cualitativa-cochrane-campbell`](../sintesis-evidencia-cualitativa-cochrane-campbell/SKILL.md) para elegir la guía de reporte del método.
9. Para otras síntesis con método JBI, coordinar la conducción con [`$sintesis-evidencia-jbi`](../sintesis-evidencia-jbi/SKILL.md) y verificar la guía de reporte que corresponda al producto.
10. Si el usuario solo pide auditar un manuscrito existente, no rehacer la revisión ni cambiar criterios sin autorización.

## Resultado esperado

Mantener trazabilidad entre pregunta, protocolo, búsqueda, registros, informes, estudios, decisiones, extracción, análisis y reporte. Entregar, según alcance:

- justificación y pregunta estructurada;
- protocolo versionado y registro o razón de no registro;
- estrategias completas por fuente y bitácora de búsquedas;
- conjunto bruto, deduplicado y seleccionado;
- razones de exclusión a texto completo;
- relación correcta entre registros, informes y estudios;
- evaluación de riesgo de sesgo y, cuando proceda, certeza;
- extracción y síntesis trazables;
- conteos coherentes y diagrama PRISMA adecuado;
- matriz de la lista de reporte aplicable con ubicación y evidencia;
- limitaciones, financiación, conflictos y disponibilidad de materiales.

## Flujo de trabajo

### 1. Definir necesidad, pregunta y alcance

- Localizar revisiones previas y explicar por qué se requiere una nueva, actualización o revisión viva.
- Formular objetivos y preguntas con PICO u otro marco pertinente; no forzar PICO fuera de preguntas de intervención.
- Definir población o contexto, fenómeno/intervención, comparadores, resultados, diseños, idiomas, periodo y fuentes.
- Separar criterios de elegibilidad de filtros técnicos de búsqueda.
- Identificar usuarios, decisiones que informará la revisión y productos requeridos.

Puerta: la pregunta es respondible, la necesidad está justificada y los datos requeridos pueden observarse.

### 2. Seleccionar documentos PRISMA aplicables

- Base: PRISMA 2020 para el informe final de una revisión sistemática. Para una revisión de alcance, usar PRISMA-ScR como lista de reporte.
- Protocolo de revisión sistemática: PRISMA-P 2015. Para una revisión de alcance, seguir la orientación de protocolo del método de conducción declarado.
- Búsqueda: PRISMA-S.
- Resumen: PRISMA 2020 for Abstracts.
- Extensión temática o de diseño: añadir solo la oficial que corresponda.

Registrar versión, referencia, URL oficial, fecha de consulta y justificación. No mezclar listas como si todos sus ítems fueran obligatorios para toda revisión.

### 3. Construir y congelar el protocolo

Aplicar [protocolo y búsqueda](references/protocolo-busqueda.md). Especificar antes de revisar resultados:

- pregunta, objetivos y elegibilidad;
- fuentes, cadenas, límites y búsqueda complementaria;
- deduplicación y unidad de selección;
- revisores, pilotaje y resolución de desacuerdos;
- datos, resultados y supuestos;
- riesgo de sesgo, síntesis, heterogeneidad y sensibilidad;
- sesgo de publicación y certeza cuando correspondan;
- subgrupos, metarregresión u otros análisis planificados;
- enmiendas, actualización de búsqueda, datos y código compartibles.

Versionar el protocolo. Registrar toda desviación con fecha, motivo, impacto y etapa en que se decidió. No reescribir el protocolo retrospectivamente para que coincida con los resultados.

### 4. Diseñar y ejecutar búsquedas reproducibles

- Seleccionar bases, registros y otras fuentes por cobertura y complementariedad, no por cuota.
- Conservar la estrategia completa tal como se ejecutó para cada fuente: plataforma, campos, sintaxis, límites y fecha.
- Registrar deduplicación, automatización, búsqueda de citas, referencias, literatura gris y contacto con autores cuando se usen.
- Identificar quién diseñó, revisó y ejecutó la búsqueda.
- Exportar resultados brutos sin sobrescribirlos y conservar fecha, formato y procedencia.
- Actualizar la búsqueda cerca del cierre si el protocolo, la revista o la velocidad del campo lo requieren.

No afirmar exhaustividad absoluta. Describir fuentes no accesibles y su impacto.

### 5. Deduplicar y seleccionar

- Distinguir **registro**, **informe** y **estudio**; varios informes pueden corresponder a un estudio.
- Preservar el conjunto bruto y documentar reglas/herramienta de deduplicación.
- Pilotear criterios con una muestra antes del cribado definitivo.
- Registrar decisiones por fase y revisor; resolver desacuerdos como indique el protocolo.
- Conservar una razón primaria, específica y mutuamente interpretable por informe excluido a texto completo.
- No inventar conteos ausentes a partir del diagrama o del manuscrito.

Si trabaja un solo revisor, declararlo y explicar las salvaguardas adoptadas; no simular doble revisión.

### 6. Extraer, evaluar y sintetizar

Aplicar [evaluación y síntesis](references/evaluacion-sintesis.md).

- Pilotear el formulario y conservar localizadores para cada dato.
- Usar una herramienta de riesgo de sesgo apropiada al diseño; no confundir calidad de reporte con riesgo de sesgo.
- Definir medidas de efecto y transformaciones antes de combinar resultados.
- Sintetizar solo grupos defendibles; documentar exclusiones de cada síntesis.
- Explicar heterogeneidad, datos faltantes, sensibilidad, sesgo de reporte y certeza cuando sean aplicables.
- Separar ausencia de evidencia de evidencia de ausencia.
- Mantener conclusiones proporcionales al corpus, riesgo de sesgo y certeza.

Un metaanálisis no es obligatorio. No combinar estudios incompatibles para producir una estimación global.

### 7. Construir el flujo PRISMA

Para revisiones de alcance, comprobar los conteos y razones de exclusión según PRISMA-ScR, ítem 14. Para revisiones con PRISMA 2020, leer [flujo y trazabilidad](references/flujo-trazabilidad.md) y elegir la plantilla oficial según el tipo de revisión y las fuentes consultadas.

Partir de registros reales y decisiones persistidas. Comprobar la aritmética con:

```text
python revision-sistematica-prisma/scripts/auditar_prisma.py flow-check \
  --input revision-sistematica-prisma/assets/conteos-flujo-ejemplo.json
```

El script detecta incoherencias mecánicas; no genera evidencia ni valida la corrección de las decisiones.

### 8. Redactar y auditar el informe

Para una revisión de alcance, auditar la lista oficial PRISMA-ScR durante la redacción y registrar ubicación y evidencia por ítem. El comando `checklist-audit` y la matriz siguiente están diseñados para PRISMA 2020.

Para el reporte con PRISMA 2020, usar su lista durante la redacción, no solo al final. Para cada subítem registrar estado, sección/página y evidencia concreta en una copia de `assets/matriz-prisma-2020.csv`.

```text
python revision-sistematica-prisma/scripts/auditar_prisma.py checklist-audit \
  --input ruta/matriz-prisma-2020.csv --out ruta/auditoria-prisma.json
```

Estados permitidos:

- `complete`: ubicación y evidencia verificables;
- `partial`: existe información insuficiente;
- `missing`: no se reportó;
- `not_applicable`: no corresponde y se justifica en notas;
- `unverifiable`: el manuscrito afirma algo sin artefacto comprobable.

No marcar un ítem como completo por la presencia de una palabra clave. Revisar el contenido y, para usuarios nuevos, consultar la explicación y elaboración oficial.

### 9. Preparar el paquete reproducible

Incluir, según permisos y licencias:

- protocolo y enmiendas;
- estrategias y bitácora de búsquedas;
- reglas de deduplicación y selección;
- lista de excluidos a texto completo con razón;
- formularios, matrices y diccionario de datos;
- scripts de análisis y versiones de software;
- lista PRISMA cumplimentada y diagrama;
- datos derivados compartibles y condiciones de acceso.

No publicar textos completos de terceros sin autorización.

## Auditoría y bloqueos

Detener la afirmación de cumplimiento y reportar el problema cuando haya:

- conteos inventados, negativos o incompatibles entre fases;
- estrategias de búsqueda no conservadas;
- criterios cambiados sin enmienda;
- exclusiones a texto completo sin razones;
- mezcla de registros, informes y estudios;
- síntesis sin vínculo a estudios o datos extraídos;
- herramienta de riesgo de sesgo inadecuada o aplicación no documentada;
- metaanálisis incompatible o sin medida de efecto definida;
- matriz marcada como completa sin ubicación/evidencia;
- extensión PRISMA equivocada para el producto;
- afirmación de que PRISMA demuestra calidad metodológica.

Clasificar el cierre como:

- `READY_TO_REPORT`: artefactos y reporte verificables;
- `READY_WITH_LIMITATIONS`: faltas no críticas descritas con efecto;
- `REQUIRES_AMENDMENT`: cambio metodológico que exige enmienda;
- `INCOMPLETE_REPORTING`: faltan elementos PRISMA reportables;
- `BLOCKED`: no puede reconstruirse el proceso o hay evidencia/conteos no fiables.

## Coordinación

- `$gestor-referencias-academicas`: localizar, verificar y citar fuentes; el protocolo decide elegibilidad.
- `$automatizador-referencias`: deduplicación y metadatos; no decide inclusión.
- [Filtro editorial](../filtro-editoriales-depredadoras/SKILL.md): aportar evidencia de procedencia y las comprobaciones bibliográficas que solicite el protocolo. Mantener la política de DOI de la selección bibliográfica ordinaria fuera del cribado. El método de conducción y el protocolo determinan la elegibilidad. Conforme al ítem 5 de PRISMA 2020, reportar los criterios de inclusión y exclusión efectivamente usados y cómo se agruparon los estudios para las síntesis.
- `$preprocesador-documentos`: convertir y segmentar textos obtenidos legítimamente.
- `$gestor-tablas-figuras-pies`: integrar diagrama, tablas y llamadas en el manuscrito.
- `$redaccion-articulo-cientifico-imryd`: adaptar el informe a revista sin alterar método o resultados.
- `$revisor-citas-consistencia-bibliografica`: cierre de correspondencia entre citas y referencias.

Consultar [fuentes oficiales](references/fuentes-oficiales.md), [selector de extensiones](references/seleccion-guia-extension.md), [protocolo y búsqueda](references/protocolo-busqueda.md), [evaluación y síntesis](references/evaluacion-sintesis.md), [flujo y trazabilidad](references/flujo-trazabilidad.md) y [matriz de reporte](references/matriz-reporte-prisma-2020.md) solo cuando la fase lo requiera.
