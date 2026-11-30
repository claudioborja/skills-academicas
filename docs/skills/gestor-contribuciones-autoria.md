# Gestor de contribuciones y autoría

Selecciona, aplica y audita taxonomías de contribución, criterios de autoría y formatos de metadatos según la obra y su destino. Usar para declaraciones de contribuciones, orden y elegibilidad de autoría, reconocimientos, datasets, software, libros, traducciones, JATS, Crossref, DataCite, ORCID o grafos de procedencia; no usar CRediT como criterio automático de autoría ni para resolver disputas sin la política aplicable.

## Ejemplo de uso

```text
Usa $gestor-contribuciones-autoria para elegir y aplicar el perfil de contribuciones, autoría y metadatos adecuado para esta obra.
```

## Guía operativa

### Responsabilidad

Determinar qué aportó cada participante, quién cumple los criterios de autoría aplicables y cómo registrar esa información en la obra y sus metadatos. Mantener diferenciadas tres capas:

1. **Contribución:** tareas realmente realizadas, normalmente descritas con CRediT u otro vocabulario especializado.
2. **Autoría y responsabilidad:** criterios que determinan firma, aprobación y rendición de cuentas.
3. **Representación técnica:** formato usado para intercambiar nombres, identificadores, roles y procedencia.

CRediT no determina la autoría, el orden de firma ni la importancia de cada aporte. ORCID sirve para identificar personas. JATS, Crossref, DataCite, CodeMeta, CFF, MARC y PROV-O transportan u organizan información, pero no reemplazan la política de autoría.

### Información mínima

Antes de seleccionar un perfil, identificar:

- tipo de obra o recurso;
- si constituye una salida de investigación;
- disciplina y política de la revista, editorial, repositorio o institución;
- personas y organizaciones participantes;
- tareas efectivamente realizadas y evidencia disponible;
- necesidad de decidir autoría, reconocimientos u orden de firma;
- destinos de metadatos y formatos exigidos;
- identificadores autenticados disponibles, especialmente ORCID.

Para una orientación preliminar, no hace falta exigir todos los datos. Señalar lo que se desconoce y evitar presentar supuestos como asignaciones definitivas.

### Selección del perfil

Usar [selección de perfiles](../../gestor-contribuciones-autoria/references/seleccion-perfiles.md) y aplicar solo las capas necesarias:

- **Artículo, tesis, revisión o informe de investigación:** CRediT como núcleo.
- **Biomedicina:** ICMJE para elegibilidad, CRediT para contribuciones y COPE para integridad o disputas.
- **Dataset:** CRediT más DataCite Contributor Types; añadir el esquema real del repositorio.
- **Software de investigación:** CRediT más CodeMeta o CFF según el artefacto de entrega.
- **Libro, capítulo, traducción o catálogo:** MARC Relator Terms para relaciones bibliográficas; añadir CRediT únicamente si se documentan contribuciones a una salida de investigación.
- **JATS o depósito Crossref:** conservar los roles canónicos y mapearlos según la versión del esquema del destino.
- **Grafo de conocimiento o procedencia:** CRO para granularidad ontológica y PROV-O para agentes, actividades y entidades.

Si el destino tiene una política explícita, esta prevalece sobre el perfil general. No acumular vocabularios: cada uno debe cubrir una necesidad concreta.

Puede obtenerse una recomendación mecánica inicial con:

```text
python gestor-contribuciones-autoria/scripts/seleccionar_perfil.py \
  --input gestor-contribuciones-autoria/assets/contexto-ejemplo.json
```

El selector no evalúa contribuciones personales ni adjudica autoría. Su salida debe revisarse contra las instrucciones actuales del destino.

### Flujo de trabajo

#### 1. Congelar la autoridad aplicable

Registrar la política de la revista, editorial, universidad, repositorio o financiador, con versión o fecha de consulta. Si varias reglas compiten, aplicar esta precedencia:

1. encargo y requisitos legales o institucionales obligatorios;
2. política vigente del destino;
3. criterio disciplinar reconocido;
4. taxonomía general;
5. convención local documentada.

No adoptar de forma retroactiva otra norma con el único fin de justificar una lista de autores ya acordada.

#### 2. Inventariar contribuciones reales

Entrevistar a los participantes o pedirles confirmación. Registrar las tareas observables, los artefactos y el periodo. Luego asignar a cada aporte el término canónico correspondiente. Una persona puede asumir varios roles y varias personas pueden compartir uno.

Usar [roles CRediT](../../gestor-contribuciones-autoria/references/roles-credit.md) para evitar asignaciones basadas únicamente en el cargo, antigüedad, financiación, supervisión nominal o posición jerárquica. No asignar contribuciones a herramientas de IA ni tratarlas como autoras responsables.

#### 3. Evaluar autoría por separado

Leer [autoría y responsabilidad](../../gestor-contribuciones-autoria/references/autoria-responsabilidad.md). Aplicar todos los criterios acumulativos cuando la política lo exija. Clasificar cada participación como:

- autoría confirmada;
- colaboración no autoral o reconocimiento;
- contribución organizacional;
- pendiente de confirmación;
- conflicto que requiere mediación institucional.

No inferir el orden de autoría desde la cantidad de roles CRediT. Registrar el criterio de orden por separado y obtener aprobación de todos los autores.

#### 4. Mapear al formato de destino

Leer [representación técnica](../../gestor-contribuciones-autoria/references/representacion-tecnica.md) solo para los destinos solicitados. Mantener el término canónico junto con su vocabulario y, cuando exista, URI o código. Conservar nombres de visualización separados de identificadores y afiliaciones.

No prometer interoperabilidad sin validar la versión exacta del esquema, los campos admitidos y el resultado exportado.

#### 5. Confirmar y cerrar

Entregar una matriz editable basada en `assets/matriz-contribuciones.csv` con:

- persona u organización;
- ORCID u otro identificador autenticado, si existe;
- condición de autor, colaborador o reconocimiento;
- roles CRediT y roles especializados;
- evidencia o artefacto asociado;
- confirmación del participante;
- norma aplicada y destino técnico;
- conflictos, vacíos y fecha de revisión.

Solicitar confirmación explícita de las personas antes de publicar la declaración. Preservar el historial si cambia la lista de autores o sus roles.

### Controles

Bloquear una declaración definitiva cuando:

- falta la política requerida para decidir autoría;
- se asignan roles solo por cargo, prestigio o financiación;
- una persona no confirmó sus contribuciones;
- se confunde corrección de estilo, traducción o apoyo administrativo con autoría automática;
- se intenta registrar una herramienta de IA como autora;
- el orden de firma se deduce de CRediT sin acuerdo documentado;
- el esquema de destino no admite el término o la versión propuesta;
- existe una disputa no resuelta que debe tratar la institución.

Clasificar el resultado como `PERFIL_RECOMENDADO`, `MATRIZ_PENDIENTE_DE_CONFIRMACION`, `LISTO_PARA_DECLARACION`, `REQUIERE_POLITICA_AUTORIA`, `REQUIERE_MAPEO_TECNICO` o `CONFLICTO_DE_AUTORIA`.

### Coordinación

- `$editor-en-jefe`: sitúa la obra, el destino y la etapa.
- `$redaccion-articulo-cientifico-imryd`: integra la declaración en el manuscrito sin alterar el diseño del estudio.
- `$gestor-referencias-academicas`: verifica y cita normas o políticas cuando deban documentarse.
- `$gestor-codigo-tecnico-editorial`: presenta fragmentos CodeMeta, CFF, XML o JSON como contenido editorial.
- `$maquetacion-academica-preentrega`: comprueba que la declaración final permanezca legible y editable.
- `$respondedor-observaciones-academicas`: gestiona solicitudes de cambio de autoría o contribución de revisores y editores.

Consultar [fuentes oficiales](../../gestor-contribuciones-autoria/references/fuentes-oficiales.md) antes de afirmar vigencia, obligatoriedad o compatibilidad técnica.

## Recursos incluidos

### Herramientas automatizadas

| Recurso | Función |
| --- | --- |
| [`scripts/seleccionar_perfil.py`](../../gestor-contribuciones-autoria/scripts/seleccionar_perfil.py) | Recomienda un perfil de contribución, autoría y metadatos desde contexto JSON. |

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/autoria-responsabilidad.md`](../../gestor-contribuciones-autoria/references/autoria-responsabilidad.md) | Autoría, responsabilidad e integridad |
| [`references/fuentes-oficiales.md`](../../gestor-contribuciones-autoria/references/fuentes-oficiales.md) | Fuentes oficiales |
| [`references/representacion-tecnica.md`](../../gestor-contribuciones-autoria/references/representacion-tecnica.md) | Representación técnica |
| [`references/roles-credit.md`](../../gestor-contribuciones-autoria/references/roles-credit.md) | Roles CRediT |
| [`references/seleccion-perfiles.md`](../../gestor-contribuciones-autoria/references/seleccion-perfiles.md) | Selección de perfiles |

### Plantillas y recursos

| Recurso | Función |
| --- | --- |
| [`assets/contexto-ejemplo.json`](../../gestor-contribuciones-autoria/assets/contexto-ejemplo.json) | Datos estructurados o ejemplo: Contexto ejemplo. |
| [`assets/matriz-contribuciones.csv`](../../gestor-contribuciones-autoria/assets/matriz-contribuciones.csv) | Plantilla o registro editable: Matriz contribuciones. |

### Pruebas

| Recurso | Función |
| --- | --- |
| [`tests/test_seleccionar_perfil.py`](../../gestor-contribuciones-autoria/tests/test_seleccionar_perfil.py) | Pruebas funcionales del selector de perfiles de contribución y autoría. |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../gestor-contribuciones-autoria/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`gestor-contribuciones-autoria/SKILL.md`](../../gestor-contribuciones-autoria/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
