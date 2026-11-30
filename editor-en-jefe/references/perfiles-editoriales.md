# Perfil del proyecto y precedencia

Consultar al iniciar una obra o cuando cambien método, norma, formato o restricciones. Registrar la selección en la ficha editorial existente; no crear una nueva ficha para una corrección breve.

## Prioridad

1. Instrucciones expresas del usuario y requisitos institucionales/editoriales identificados.
2. Protocolo metodológico aprobado, dentro de su ámbito de investigación. Una instrucción que lo cambie exige registrar la enmienda, no sustituirlo silenciosamente.
3. Norma de citación seleccionada y perfil editorial del proyecto.
4. Valores operativos de herramientas, que no constituyen normas académicas.

La norma de cita no decide la inclusión de estudios. Con Kitchenham activo, conservar su protocolo, selección, calidad, extracción y trazabilidad; no introducir PRISMA, sus conteos ni un filtro nuevo de DOI desde skills auxiliares. Si una exigencia externa resulta incompatible, explicitar el conflicto antes de declarar cumplimiento.

Con `$revision-sistematica-prisma` activo, PRISMA gobierna el reporte y las extensiones aplicables, mientras el método de conducción declarado gobierna la ejecución. Ningún perfil editorial puede completar retroactivamente búsquedas, cribado, conteos o evaluaciones ausentes.

## Campos de la ficha

- Producto y lector: libro, tesis, artículo, informe o intervención breve.
- Método y protocolo, si existen.
- Norma bibliográfica: APA 7, IEEE u otra indicada; no cambiar una norma consistente sin encargo.
- Política de fuentes: DOI, fecha, tipos documentales, acceso, idioma y excepciones documentadas.
- Formato: plantilla, tamaño, márgenes, fuente, interlineado y lengua.
- Extensión: objetivo de la obra y límites contractuales; diferenciar orientación y requisito.
- Perfil de estilo: voz, conservación del contenido y umbrales orientativos de auditoría.

## Perfiles disponibles

### Fuentes con DOI

Perfil predeterminado para seleccionar nuevas fuentes de una obra ordinaria. Exigir DOI verificable que corresponda al recurso exacto y acceso al texto completo. Preferir PDF en español si la pertinencia y la calidad son equivalentes. Aplicar el [filtro editorial](../../filtro-editoriales-depredadoras/SKILL.md) para registrar por separado admisibilidad, dictamen editorial y evidencia. La lectura del texto pertinente sigue siendo necesaria antes de citarlo.

Registrar el DOI como requisito de la selección bibliográfica ordinaria, separado de APA o IEEE. Si el encargo se limita a formatear una bibliografía, conservar las fuentes existentes.

En revisiones sistemáticas nuevas y en curso, aplicar la guía original y el método de conducción declarado. Mantener el perfil de fuentes con DOI fuera de la elegibilidad de la revisión. Si su protocolo establece un criterio propio sobre DOI, aplicar ese criterio en la fase prevista y atribuirlo al protocolo. Tramitar cambios únicamente con arreglo al método y al procedimiento de enmienda que correspondan.

La ausencia de fecha se trata según la norma seleccionada salvo prohibición editorial expresa. La lectura real y la prohibición de inventar fuentes se conservan en todos los perfiles.

### Maqueta editorial de libro

Valores históricos disponibles: DOCX, A4, márgenes de 2,5 cm, Times New Roman 12, interlineado 1,5, cuerpo justificado y lengua es-EC cuando corresponda. Coinciden con los valores operativos del conversor; no describirlos como APA estricto. Una plantilla o especificación del proyecto puede reemplazarlos.

Cuando el encargo requiera diseño profesional, `$disenador-maquetador-word` debe convertir estas decisiones o las de la plantilla en un sistema coherente de estilos, secciones, navegación y composición editable. Los valores históricos no constituyen por sí solos una dirección visual ni deben reemplazar una maqueta aprobada.

### Libro académico extenso

Objetivo opcional de 105–150 páginas, incluidas las preliminares y la bibliografía. Aplicar únicamente cuando sea adecuado a la obra o esté acordado; no imponerlo a artículos, informes ni a cualquier manuscrito por defecto. No rellenar contenido para alcanzar páginas.

### APA 7 estricto

Usar las referencias APA de la skill bibliográfica y de maquetación. Seleccionar perfil estudiantil/profesional o alcance institucional. `--apa7-strict` aplica formato base, no certifica todo APA; completar controles humanos y renderizado. Las diferencias institucionales se documentan como excepciones. Idioma es-EC, fuente exclusiva, cuota posterior de 60 palabras, acceso abierto y prohibición de glosarios tabulares no son requisitos universales APA.

### Conservación de prosa desarrollada

Orientaciones históricas, no puertas de aprobación: conservar 95–110 % de prosa editable y usar 90–180 palabras como referencia para párrafos de desarrollo; investigar rachas de párrafos de menos de 60 palabras. Son señales para revisión, no pruebas de calidad ni obligación de alargar. El encargo de resumir, la voz del autor y la función de cada bloque prevalecen.

El analizador de humanización permite ajustar `--min-ratio`, `--max-ratio` y `--short-words`; registrar los valores elegidos. Otros auditores pueden conservar umbrales operativos propios: documentarlos y no convertir sus alertas en exigencias normativas.
