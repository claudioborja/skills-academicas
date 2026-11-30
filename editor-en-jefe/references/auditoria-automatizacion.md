# Auditoria de automatizacion de skills

Registro de mantenimiento de las automatizaciones existentes. Consultarlo al revisar cobertura o evolución de herramientas; no es un paso obligatorio del flujo editorial ni un certificado de validación vigente.

La incorporación posterior de `$revision-sistematica-prisma` reemplaza el enrutamiento PRISMA descrito originalmente para `$explorador-temas-articulos`: el explorador conserva preparación preliminar; la nueva skill gobierna guía, extensiones, flujo y checklist.

## Objetivo

Reducir consumo de tokens delegando tareas mecanicas a scripts locales: conversion documental, segmentacion, proteccion de bloques, auditoria bibliografica, inventario documental, exploracion de temas, propuesta de articulos, seleccion inicial de perfiles de contribucion, verificacion reproducible de resultados, visualizacion y revision IMRyD.

## Automatizaciones implementadas

| Skill | Scripts | Funcion |
| --- | --- | --- |
| `preprocesador-documentos` | `documento_a_markdown.py`, `segmentar_manuscrito.py`, `proteger_bloques.py` | Convierte PDF/DOCX/HTML/TXT/MD, segmenta manuscritos y detecta bloques protegidos. |
| `automatizador-referencias` | `doi_a_referencia.py`, `auditar_citas_bibliografia.py`, `inventario_fuentes.py`, `normalizar_referencias.py` | Audita citas, DOI, bibliografia y fuentes descargadas. |
| `auditor-documental-academico` | `inventariar_documento.py`, `inventariar_tablas_figuras.py`, `auditar_terminologia.py`, `check_preentrega.py`, `analizar_repeticiones.py` | Inventaria estructura, tablas, figuras, terminos, preentrega y repeticiones. |
| `auditor-articulo-imryd` | `auditar_imryd.py`, `matriz_objetivo_metodo_resultados.py`, `check_envio_revista.py` | Audita estructura IMRyD, alineacion y checklist de envio a revista. |
| `maquetacion-academica-preentrega` | `markdown_a_txt_final.py` | Convierte entregas finales Markdown a TXT limpio sin marcas de estilo; para libros produce `libro_completo.txt`. |
| `humanizador` | `analizar_marcas_ia.py`, `analizar_reporte_compilatio.py`, `documento_a_perfil_estilo.py`, `comparar_con_perfil_estilo.py`, `perfilar_y_comparar_estilo.py` | Detecta marcas mecanicas, interpreta reportes de similitud/IA, extrae perfil de estilo desde PDF/DOCX/MD/TXT/HTML, guarda cada estilo en `styles/<nombre>` dentro del skill y compara borradores contra la voz objetivo sin alterar citas o fuentes. |
| `explorador-temas-articulos` | `generar_protocolo_revision.py`, `cribar_fuentes_revision.py`, `clasificar_literatura.py`, `matriz_estado_arte.py`, `proponer_temas.py`, `seleccionar_metodologia.py`, `tabular_visualizar.py` | Prepara borradores de protocolo, cadenas, deduplicación y conteos preliminares; clasifica literatura, detecta vacíos, orienta guías y genera tablas/gráficos. No certifica PRISMA. |
| `revision-sistematica-prisma` | `auditar_prisma.py` | Audita la aritmética de rutas del flujo PRISMA 2020 y la cobertura documentada de sus 42 subítems; no certifica rigor científico. |
| `verificador-resultados-investigacion` | `verificar_resultados.py` | Reproduce porcentajes, sumas, medias, totales y controles de consistencia declarados; genera informe consolidado e informes individuales sin modificar fuentes. No certifica diseño ni interpretación. |
| `gestor-contribuciones-autoria` | `seleccionar_perfil.py` | Recomienda taxonomías, criterios y formatos por producto y destino; no asigna roles a personas ni decide autoría. |
| `respondedor-observaciones-academicas` | `observaciones_a_matriz.py` | Convierte observaciones dispersas en matriz de respuesta. |
| `filtro-editoriales-depredadoras` | `check_editorial_risk.py --file` | Busca coincidencias por nombre o alias en la lista local para corroborarlas durante la evaluación. |
| `gestor-referencias-academicas` | `pdf_a_contexto.py --profile fuente|imryd|tesis` | Extrae contexto compacto de PDFs con perfiles de lectura. |

## Flujo recomendado

1. Si llega PDF/DOCX/HTML/TXT/MD largo: usar `$preprocesador-documentos`.
2. Si se buscan temas, similares, vacíos o líneas posibles: usar `$explorador-temas-articulos`. Si la revisión se reportará con PRISMA: transferir los insumos a `$revision-sistematica-prisma`.
3. Si hay literatura o fuentes, usar `$automatizador-referencias` para inventariar metadatos y pasar sus candidatos al `$filtro-editoriales-depredadoras` cuando se seleccionen fuentes nuevas o se audite su admisibilidad o procedencia. Reutilizar los dictámenes con evidencia vigente.
4. Si ya hay manuscrito convertido: usar `$auditor-documental-academico`.
5. Si hay resultados comprobables o contradictorios: usar `$verificador-resultados-investigacion` antes de fijar discusión y conclusiones.
6. Si el producto sera articulo cientifico: usar `$auditor-articulo-imryd` y luego `$redaccion-articulo-cientifico-imryd`.
7. Si deben declararse contribuciones, evaluar autoría o exportar roles: usar `$gestor-contribuciones-autoria`.
8. Si hay que reducir prosa mecanica o alinear una voz con documentos modelo: usar `$humanizador`.
9. Si hay libro o manuscrito final en Markdown: usar `$maquetacion-academica-preentrega` para generar `.txt` limpio.
10. Si hay observaciones: usar `$respondedor-observaciones-academicas`.

## Estado

Actualización de portabilidad: usar `editor-en-jefe/scripts/ejecutar.py` y las instrucciones de [portabilidad](portabilidad.md) para Linux, Windows y macOS. El preprocesador comparte una implementación Python y ofrece lanzadores POSIX y PowerShell. Los entornos virtuales se separan por plataforma, arquitectura y versión de Python; no forman parte del código portable. Las comprobaciones locales no equivalen a ejecución nativa en los tres sistemas.

- Implementado y probado con archivos de muestra.
- Todas las skills principales validan con `quick_validate.py`.
- Los scripts Python compilan.
- Las rutas son portables dentro de `skills/`.

## Nota sobre visualizacion

`explorador-temas-articulos/scripts/tabular_visualizar.py` genera siempre CSV, JSON y Markdown. Genera PNG si `matplotlib` esta instalado; si no, deja advertencia y conserva las tablas.
