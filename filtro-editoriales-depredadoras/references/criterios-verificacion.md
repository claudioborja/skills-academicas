# Criterios de verificación editorial

## Principio de uso

Evalúa la admisibilidad del recurso y la confiabilidad de la entidad por separado. Usa las listas de alerta y las coincidencias por nombre para orientar la búsqueda de pruebas. Corrobora la identidad de la entidad antes de atribuirle cualquier hallazgo.

En revisiones sistemáticas, remite al responsable del cribado la evidencia editorial y las comprobaciones bibliográficas solicitadas. El protocolo determina sus efectos sobre la selección. Aplica las reglas de admisibilidad y uso de esta guía a la selección bibliográfica ordinaria.

## Fuentes de verificación prioritarias

- [DOI Foundation](https://www.doi.org/), [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) y [DataCite](https://support.datacite.org/docs/api) para resolver DOI y cotejar metadatos según la agencia de registro.
- [Think. Check. Submit.](https://thinkchecksubmit.org/journals/) para orientar la comprobación del sitio, la identidad y las prácticas de la revista.
- [Principios de COPE, DOAJ, OASPA y WAME](https://doaj.org/apply/transparency/) para verificar transparencia sobre propiedad, revisión por pares, comité editorial, costos, preservación y políticas de ética.
- Latindex: para revistas de América Latina, el Caribe, España y Portugal; revisar Directorio, Catálogo 2.0, guía de revistas espurias y criterios de calidad editorial.
- SciELO y Redalyc: señales positivas cuando la revista aparece oficialmente y el registro coincide con ISSN, URL y título.
- Scopus Sources y Web of Science Master Journal List: verificar cobertura actual y posibles discontinuaciones.
- Beall's List y PredatoryJournals.org: usar como fuentes de alerta, no como sentencia única.
- Casos oficiales o legales: tratar como evidencia fuerte cuando existan, por ejemplo OMICS y la sentencia documentada por FTC.

## Admisibilidad del recurso

1. Resuelve el DOI mediante `https://doi.org/` y coteja el título, la autoría y la publicación. Usa año, volumen, páginas, tipo de recurso o versión cuando aporten evidencia para confirmar la identidad.
2. Usa la agencia que registró el DOI. Si Crossref carece de registro, comprueba la agencia correspondiente antes de declarar el identificador no verificable. Una diferencia explicable, como el año de publicación anticipada y el del número, requiere verificación en la ficha oficial.
3. Confirma que se puede consultar el texto completo del recurso. Una ficha, un resumen o una página con acceso restringido sin acceso autorizado dejan este requisito incumplido.
4. Excluye el recurso si falta su DOI, si el DOI corresponde a otro objeto o si su correspondencia sigue sin verificarse. Registra la causa exacta, incluida una interrupción temporal si la hubo, y conserva la exclusión mientras falte la comprobación. Excluye también el recurso cuyo texto completo no esté accesible.

## Identidad y prácticas editoriales

1. Contrasta el título, el ISSN o eISSN, la entidad responsable y el dominio oficial. Distingue el sitio principal de un repositorio, agregador o portal secundario autorizado.
2. Busca el registro oficial de cada índice declarado. Registra el período de cobertura y comprueba si incluye el año del recurso cuando sea pertinente. Distingue cobertura vigente, cobertura interrumpida y afirmación sin corroborar. Conserva el estado de incertidumbre si el registro no está accesible.
3. Comprueba que la revista describe el proceso de revisión por pares, identifica al comité y sus afiliaciones, publica todos los costos o declara que no cobra y explica su plan de preservación.
4. Si una lista o su script devuelve una coincidencia, verifica qué entidad figura realmente, qué hecho está documentado y cuándo ocurrió. Incluso un alias exacto requiere cotejo con identificadores y evidencia independiente.

## Señales rojas

- Resolución oficial, sanción o historial documentado de prácticas engañosas atribuibles a la entidad evaluada.
- Suplantación confirmada mediante el contraste del dominio y la identidad registrada, incluido el uso indebido del nombre, logotipo o ISSN de otra revista.
- Declaración de indexación, métrica o acreditación contradicha por la fuente oficial, tras confirmar la identidad y el período al que se refiere.
- Aceptación garantizada, revisión simulada, uso indebido de identidades editoriales o cargos ocultos hasta después del envío, cuando exista evidencia verificable.

## Señales amarillas

- Cobertura interrumpida o declaración de indexación aún sin corroborar.
- Revista regional con poca información pública pero vínculo institucional real.
- Políticas de costos, revisión por pares o preservación incompletas, o afiliaciones editoriales sin verificar.
- Revista en repositorio regional legítimo, pero fuera de Catálogo 2.0 o sin preservación clara.
- Nombre genérico o parecido a revistas conocidas.
- Volumen de publicación anómalo, números especiales masivos o alcance excesivamente amplio que requieren contexto.

## Señales verdes

- Registro verificable en DOAJ, SciELO, Redalyc, Latindex Catálogo 2.0, Scopus o WoS.
- Sitio oficial seguro, políticas editoriales claras y preservación declarada.
- Comité editorial verificable.
- APC transparente o política explícita de no cobro.
- Revisión por pares clara, no garantizada y con tiempos plausibles.

## Tratamiento de América Latina y el Caribe

Evita asumir que una revista regional de acceso abierto es sospechosa solo por no pertenecer a una gran editorial comercial. La evidencia revisada destaca que América Latina tiene una tradición fuerte de acceso abierto no comercial mediante SciELO, Redalyc, Latindex y revistas universitarias. La evaluación debe distinguir baja calidad, zona gris, discontinuación, clonación y depredación real.

## Decisión operativa

- Con dictamen verde, usa el recurso si es admisible.
- Con dictamen amarillo, prioriza una alternativa verde. Si el recurso admisible es imprescindible, documenta la incertidumbre y el motivo de uso.
- Con dictamen rojo, descarta el recurso y busca una alternativa.
- Si falta un dictamen editorial requerido, mantén el recurso fuera de la selección hasta completar la evaluación.

## Registro de evidencia

Para cada comprobación, registra fecha, URL, identificador cuando corresponda y hallazgo. Usa la fecha de consulta en formato AAAA-MM-DD. Distingue un hallazgo corroborado, una consulta inconclusa y una comprobación fuera del alcance del encargo.

| Caso | Admisibilidad | Dictamen editorial |
| --- | --- | --- |
| Artículo sin DOI en una revista cuya identidad y buenas prácticas están corroboradas | Excluido por falta de DOI | Verde |
| DOI verificado, texto completo inaccesible y revista con cobertura interrumpida | Excluido por falta de acceso | Amarillo, con el período de cobertura documentado |
| DOI verificado, texto completo accesible y portal suplantado con pruebas | Cumple DOI y acceso | Rojo. El dictamen bloquea su uso |
| DOI aportado, pero la consulta de verificación falla temporalmente | Excluido de la selección actual hasta confirmar el DOI | Según la evidencia editorial disponible |
| Consulta únicamente sobre una revista | No aplica | Según la evidencia editorial disponible |
| Revisión con protocolo aprobado que solicita solo comprobar la procedencia de una fuente | No aplica al alcance del filtro | Remitir el dictamen y su evidencia al responsable del cribado |

