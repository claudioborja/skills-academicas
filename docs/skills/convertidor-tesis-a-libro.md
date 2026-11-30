# Convertidor Tesis A Libro

Úsalo cuando el usuario necesite transformar una tesis, tesina, trabajo de grado, disertación, informe de investigación o manuscrito universitario en un libro académico, divulgativo o profesional. Aplica para diagnosticar marcas de tesis, rediseñar índice, convertir objetivos e hipótesis en promesa editorial, adaptar marco teórico y metodología, reubicar resultados, crear capítulos legibles, eliminar lenguaje de tribunal/universidad, preparar prólogo, introducción, conclusiones, glosario, bibliografía, tablas, figuras y plan de publicación sin perder rigor ni alterar citas textuales, datos, fuentes o evidencias.

## Ejemplo de uso

```text
Usa $convertidor-tesis-a-libro para diagnosticar esta tesis y convertirla en una arquitectura de libro publicable.
```

## Guía operativa

### Objetivo

Convierte la tesis en un manuscrito de libro académico listo para su evaluación editorial. El cambio afecta al lector, el propósito, la estructura, la voz, el ritmo y los elementos paratextuales. Debe conservar el rigor académico y la trazabilidad de las fuentes. El libro desarrolla una propuesta central derivada de la tesis: no reúne temas apenas relacionados ni mantiene sin cambios el orden de los capítulos universitarios.

### Regla Central

No elimines evidencia ni alteres resultados para que el texto "parezca libro". Reubica, resume o explica los componentes académicos de acuerdo con su función editorial.

No parafrasees citas textuales, transcripciones, datos, tablas de resultados, instrumentos, referencias, DOI ni fragmentos normativos. Conserva los pasajes que constituyan evidencia o citas literales. Si requieren intervención, déjalos señalados para que el usuario decida.

No convertir, resumir ni suprimir una tabla, figura, anexo, cita extensa o dato identificable sin registrar su procedencia, su destino editorial y la aprobación necesaria. Una síntesis narrativa nunca reemplaza el original: conserva la tabla o figura fuente, o una referencia verificable a ella.

No añadas capítulos por su mera afinidad temática. En cada capítulo, indica qué parte de la pregunta, la tesis argumental, los hallazgos, los casos o la evidencia desarrolla. Si la tesis no respalda ese contenido y el usuario no autorizó ampliar el trabajo con fuentes nuevas, exclúyelo.

### Diagnóstico Inicial

Antes de reescribir, identificar:

- tipo de tesis: grado, maestría, doctorado, informe técnico, estudio de caso, investigación aplicada;
- público del futuro libro: estudiantes, docentes, profesionales, público general, especialistas;
- tipo de libro: manual, monografía, libro de texto, ensayo académico, guía aplicada, divulgación técnica;
- partes aprovechables: marco teórico, resultados, discusión, instrumentos, tablas, casos, conclusiones;
- partes que deben transformarse: planteamiento del problema, objetivos, hipótesis, justificación, metodología, defensa institucional;
- restricciones: norma de citas, confidencialidad, permisos de reproducción, datos personales, derechos de autor.
- núcleo del libro: pregunta editorial, tesis argumental y aportación basada en los hallazgos;
- mapa de evidencia: qué datos, resultados, casos y fuentes de la tesis sostienen cada capítulo;
- alcance material: extensión solicitada, formato de publicación y contenido disponible para sostenerla.

Si recibes un DOCX, PDF, HTML o manuscrito extenso, usa primero `$preprocesador-documentos` para obtener el Markdown, el inventario y los bloques protegidos. Conserva el archivo original y ejecuta `scripts/diagnosticar_tesis.py` sobre el Markdown o TXT resultante. El script no interpreta el diseño ni el contenido de un DOCX o PDF. Sus conteos orientan la revisión, pero no toman decisiones editoriales.

### Flujo De Transformación

1. Inventariar la estructura original, incluidos anexos, tablas, figuras y bloques protegidos.
2. Detectar marcas universitarias y registrar sus ubicaciones; no decidir solo por frecuencia.
3. Definir lector, tipo de libro y promesa editorial.
4. Formular la tesis argumental del libro y comprobar que procede de la evidencia disponible.
5. Diseñar el mapa capítulo -> pregunta -> evidencia antes de reescribir.
6. Elaborar y validar la matriz de conversión y el presupuesto de extensión antes de reescribir.
7. Verificar con `$verificador-resultados-investigacion` los resultados que se reutilizarán, empezando por cálculos, totales, denominadores, tablas, figuras y repeticiones contradictorias. Conservar el informe consolidado y un informe individual por hallazgo.
8. Resolver o declarar los estados `ERROR_CONFIRMADO`, `INCONSISTENTE`, `NO_VERIFICABLE` y `REQUIERE_REVISION_METODOLOGICA` antes de convertirlos en afirmaciones editoriales. No corregir silenciosamente ni inferir valores faltantes.
9. Convertir el índice de tesis en índice de libro, con progresión acumulativa.
10. Reubicar metodología, resultados y anexos según su utilidad, sin aislar los datos en un único capítulo cuando sostienen argumentos posteriores.
11. Resolver antes de publicar los permisos, confidencialidad, datos personales y atribuciones pendientes.
12. Reescribir introducciones y transiciones para lector de libro.
13. Revisar la continuidad del libro y aplicar [$humanizador](../../humanizador/SKILL.md) a la prosa adaptada. Conservar el argumento y el respaldo de las afirmaciones antes de la corrección final.
14. Preparar preliminares y cierre editorial.
15. Entregar el libro a `$gestor-control-editorial-libros` cuando deba seleccionarse el front matter, documentarse la admisibilidad o prepublicación, o aplicarse un perfil BKCI declarado. No asumir que una tesis convertida usa obra completa: confirmar si los capítulos tienen autoría y citabilidad independientes.

Si el usuario solicita únicamente un diagnóstico, no reescribas. Entrega el mapa de conversión y las prioridades de trabajo.

### Qué Cambiar

#### Marcas De Tesis

Transformar o eliminar:

- "La presente investigación...";
- "El objetivo general...";
- "Los objetivos específicos...";
- "La hipótesis planteada...";
- "Se justifica porque...";
- "Capítulo I: Planteamiento del problema";
- "Capítulo II: Marco teórico";
- "Capítulo III: Metodología";
- "Capítulo IV: Resultados";
- "Trabajo presentado para optar...";
- menciones a tutor, tribunal, institución o requisitos de grado, salvo en agradecimientos si el usuario los conserva.

#### Arquitectura

Una tesis suele organizarse por exigencia metodológica. Un libro debe organizarse por progresión de lectura.

Convertir:

- problema de investigación -> pregunta editorial o necesidad del lector;
- objetivo general -> propósito del libro;
- objetivos específicos -> promesas de capítulos;
- hipótesis -> tesis argumental o eje interpretativo;
- marco teórico -> capítulo conceptual o hilo distribuido;
- metodología -> nota metodológica, anexo o sección breve;
- resultados -> capítulos analíticos, casos o hallazgos;
- discusión -> interpretación editorial;
- conclusiones -> cierre, recomendaciones o agenda de trabajo.

#### Voz

Sustituir el tono de defensa por tono de acompañamiento editorial:

- de "se realizó una investigación" a "este libro examina";
- de "la población objeto de estudio" a "el grupo analizado";
- de "los resultados obtenidos evidencian" a "los hallazgos muestran";
- de "en cumplimiento de los objetivos" a "este recorrido permite observar".

### Qué Conservar

- hallazgos y datos;
- citas y fuentes;
- instrumentos si son útiles;
- tablas o figuras con valor explicativo;
- definiciones técnicas;
- delimitaciones metodológicas necesarias;
- advertencias éticas o legales;
- anexos relevantes para reproducibilidad.

### Criterios De Decisión

Usar `references/mapa-transformacion.md` para decidir qué hacer con cada sección de tesis.

Usar `references/marcas-de-tesis.md` cuando el texto conserva lenguaje universitario o defensivo.

Usar `references/arquitectura-libro-derivado.md` al proponer un índice, distribuir resultados entre capítulos o planificar un libro de más de 100 páginas.

La matriz de conversión debe incluir, como mínimo: ubicación o sección de origen, función en la tesis, tratamiento, destino en el libro, evidencia que debe preservarse, estado de permisos/confidencialidad y la decisión o aprobación pendiente. No reescribir elementos con riesgo pendiente como si estuvieran autorizados.

El mapa de evidencia por capítulo debe indicar: propósito del capítulo, vínculo con la tesis argumental, material de origen, datos/hallazgos/casos que lo sostienen y su transición al siguiente capítulo. Un capítulo de contexto puede no repetir cifras, pero debe explicar qué problema o interpretación de la evidencia habilita; no puede quedar desconectado del núcleo investigado.

Usar otros skills del workflow después de esta conversión:

- `$verificador-resultados-investigacion` antes de reutilizar hallazgos en capítulos, sin confundir la comprobación mecánica con validación científica;
- `$gestor-continuidad-libro` para coherencia entre capítulos;
- `$revisor-citas-consistencia-bibliografica` para citas y bibliografía;
- `$gestor-tablas-figuras-pies` para aparato visual;
- `$humanizador` para naturalidad;
- `$correccion-estilo-ortotipografica` para cierre editorial;
- `$gestor-control-editorial-libros` para seleccionar el front matter y documentar admisibilidad, BKCI opcional y control prepublicación;
- `$maquetacion-academica-preentrega` antes de exportar.

### Salida Esperada

Según el pedido, entregar:

- diagnóstico de conversión;
- índice editorial propuesto;
- arquitectura argumental y mapa de evidencia por capítulo;
- tabla "tesis -> libro";
- matriz de conversión trazable, con decisiones pendientes claramente separadas;
- informe consolidado de verificación e informes individuales de intervención para resultados observados, cuando existan datos verificables;
- presupuesto de extensión por capítulo cuando se solicite una longitud objetivo;
- lista de secciones que se conservan, se resumen, se mueven o se eliminan;
- capítulos reescritos;
- preliminares de libro;
- plan de revisión final.
- perfil de control editorial y front matter aplicable cuando el libro continúe hacia publicación.

### Validación Final

Comprobar:

- el libro ya no se lee como documento presentado a un tribunal;
- la metodología queda proporcionada al lector;
- los resultados no pierden trazabilidad;
- cada resultado reutilizado tiene estado de verificación, fuente y alcance; toda corrección aprobada se propagó a tablas, discusión, conclusiones y demás derivados afectados;
- las citas y datos se conservan;
- el índice tiene progresión editorial;
- el tono es académico, claro y publicable;
- no se inventó contenido para completar el libro.
- cada transformación de evidencia, tabla, figura o anexo conserva origen y decisión editorial;
- no quedan permisos, atribuciones, datos personales o confidencialidad sin resolver en el material destinado a publicación.
- todos los capítulos desarrollan la misma tesis argumental y tienen una relación explícita con evidencia, hallazgos o casos de la investigación;
- los datos no quedan relegados a un único capítulo si fundamentan interpretaciones o aplicaciones posteriores;
- la extensión solicitada se sostiene con contenido planificado y verificable, sin relleno ni temas externos no autorizados.
- el traspaso editorial no confunde la transformación de la tesis con la admisibilidad, la revisión por pares o una garantía de indexación.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/diagnosticar_tesis.py`](../../convertidor-tesis-a-libro/scripts/diagnosticar_tesis.py) | Recurso auxiliar: Diagnosticar tesis. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/arquitectura-libro-derivado.md`](../../convertidor-tesis-a-libro/references/arquitectura-libro-derivado.md) | Arquitectura De Un Libro Académico Derivado De Una Tesis |
| [`references/mapa-transformacion.md`](../../convertidor-tesis-a-libro/references/mapa-transformacion.md) | Mapa De Transformación Tesis A Libro |
| [`references/marcas-de-tesis.md`](../../convertidor-tesis-a-libro/references/marcas-de-tesis.md) | Marcas De Tesis Que Conviene Transformar |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_diagnosticar_tesis.py`](../../convertidor-tesis-a-libro/tests/test_diagnosticar_tesis.py) | Recurso auxiliar: Test diagnosticar tesis. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../convertidor-tesis-a-libro/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`convertidor-tesis-a-libro/SKILL.md`](../../convertidor-tesis-a-libro/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
