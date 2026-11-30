# Documentación

El README principal explica cómo instalar, ejecutar y distribuir la colección. La guía del orquestador describe el orden de intervención cuando participan varias especialidades. El catálogo reúne las fichas generadas desde cada `SKILL.md`. [README principal](../README.md), [guía del orquestador](orquestador.md) y [catálogo agrupado](skills/README.md).

## Rutas rápidas

| Necesidad | Punto de entrada |
| --- | --- |
| Proyecto integral o alcance incierto | [`editor-en-jefe`](skills/editor-en-jefe.md) |
| Tesis que seguirá siendo tesis | [`constructor-tesis-academica`](skills/constructor-tesis-academica.md) |
| Transformar tesis en libro | [`convertidor-tesis-a-libro`](skills/convertidor-tesis-a-libro.md) |
| Controlar admisibilidad, front matter o prepublicación de un libro | [`gestor-control-editorial-libros`](skills/gestor-control-editorial-libros.md) |
| Artículo científico | [`redaccion-articulo-cientifico-imryd`](skills/redaccion-articulo-cientifico-imryd.md) |
| Revisión Kitchenham | [`revision-sistematica-kitchenham`](skills/revision-sistematica-kitchenham.md) |
| Reporte PRISMA | [`revision-sistematica-prisma`](skills/revision-sistematica-prisma.md) |
| Verificar resultados antes de publicarlos | [`verificador-resultados-investigacion`](skills/verificador-resultados-investigacion.md) |
| Redactar o reescribir prosa académica | [`gestor-redaccion-latinoamerica`](skills/gestor-redaccion-latinoamerica.md) |
| Pulir la voz o la fluidez de un borrador | [`humanizador`](skills/humanizador.md) |
| Diseñar y entregar un libro Word editable | [`disenador-maquetador-word`](skills/disenador-maquetador-word.md) → [`maquetacion-academica-preentrega`](skills/maquetacion-academica-preentrega.md) |

Si ya tienes un borrador, `$humanizador` puede revisar su ritmo y su voz sin modificar las citas, los datos ni el sentido. En un flujo de redacción, esa revisión se hace sobre la prosa redactada o reescrita. Las restricciones se eligen según el género del pasaje. [Restricciones generales y narrativas](../humanizador/references/prohibiciones-de-escritura.md) y [restricciones de no ficción](../humanizador/references/prohibiciones-de-no-ficcion.md).

## Guías transversales

- [Orquestador académico editorial](orquestador.md)
- [Catálogo de skills](skills/README.md)
- [Mapa de responsabilidades](../editor-en-jefe/references/mapa-responsabilidades.md)
- [Portabilidad y validación](../editor-en-jefe/references/portabilidad.md)
- [Producción editorial eficiente y criterios de entrega](../editor-en-jefe/references/produccion-editorial-eficiente.md)
- [Revisión sistemática PRISMA](../revision-sistematica-prisma/SKILL.md)
- [Fuentes oficiales PRISMA](../revision-sistematica-prisma/references/fuentes-oficiales.md)
- [Diseño y maquetación profesional en Word](../disenador-maquetador-word/SKILL.md)
- [Contribuciones, autoría y metadatos](../gestor-contribuciones-autoria/SKILL.md)
- [Control editorial de libros](../gestor-control-editorial-libros/SKILL.md)
- [Verificación de resultados e informes de intervención](../verificador-resultados-investigacion/SKILL.md)
- [Organización proporcional del proyecto de libro](../planificador-obra-academica/references/estructura-directorios-libro.md)
- [Instalación y distribución de la colección](../README.md)

El catálogo reúne 36 skills. Cada ficha muestra la invocación, los límites, la relación con otras especialidades y los recursos disponibles. También reproduce los comandos documentados en el `SKILL.md`, que contiene las instrucciones normativas. El generador actualiza las fichas. El README principal y esta guía se editan a mano.

Kitchenham orienta el método de las revisiones sistemáticas en ingeniería de software. PRISMA orienta el reporte y exige declarar por separado el método utilizado.

CRediT describe las contribuciones. La política del destino establece los criterios de autoría y los esquemas técnicos determinan la exportación. En la verificación de resultados, las herramientas reproducen operaciones y comprueban la consistencia. El juicio metodológico, disciplinar e interpretativo corresponde a la revisión humana.

Los flujos de Word generan documentos nativos con Python y comprueban su OOXML. Para la inspección visual final, usa Microsoft Word u otro motor autorizado expresamente. El flujo prescinde de LibreOffice.

La reutilización de evidencia y la revisión integrada forman parte del proceso editorial. En esta colección se aplican sin una implementación RAG o SQLite. Cualquier ahorro de tokens requiere medición y la aceptación corresponde a la editorial.
