# Gestor De Continuidad De Libro

Úsalo cuando el usuario necesite mantener continuidad temática, estilística, terminológica y estructural entre capítulos de un libro, tesis extensa o manuscrito largo, evitando repeticiones, cambios de voz y quiebres de enfoque.

## Ejemplo de uso

```text
Usa $gestor-continuidad-libro para revisar la continuidad entre estos capítulos.
```

## Guía operativa

### Objetivo

Esta skill cuida la unidad de las obras extensas. Comprueba que los capítulos sostengan una voz y un nivel de profundidad compatibles, compartan el sistema conceptual y avancen con coherencia de principio a fin.

### Cuándo usarlo

- cuando el manuscrito tiene varios capítulos
- cuando distintos bloques fueron escritos en momentos diferentes
- cuando hay sospecha de repetición o incoherencia entre secciones
- antes de cierre editorial o académico

### Flujo de trabajo

Reutilizar el registro de capítulos y decisiones descrito en [producción editorial integrada](../../editor-en-jefe/references/produccion-editorial-eficiente.md). Mientras se escribe, revisar los bloques modificados y cómo se relacionan. Al integrar el libro, hacer también una revisión global. Un cambio en una conclusión o un término puede repercutir en capítulos distantes. Evitar auditorías duplicadas y no reescribir la obra completa por rutina.

1. Identifica el propósito global y el hilo conductor.
2. Compara capítulos en voz, tono, terminología y nivel de desarrollo.
3. Compara extensión total y por sección, mediana de palabras por párrafo, densidad conceptual y rachas de párrafos breves.
4. Distingue la repetición verbal de la recapitulación que cumple una función. Localiza vacíos, compresión excesiva y quiebres de continuidad.
5. Ajusta aperturas, cierres y enlaces entre capítulos mediante recurrencia conceptual. Si el encargo incluye reescritura, revisa solo los pasajes modificados con [$humanizador](../../humanizador/SKILL.md) y conserva su función en la obra.
6. Uniforma profundidad y función de cada bloque sin forzar tamaños idénticos.
7. Si la obra pasó por una humanización, compárala con la versión anterior y recupera las explicaciones, evidencias, matices o implicaciones que una edición demasiado reductora haya eliminado.
8. Audita la continuidad alrededor de tablas y figuras. Cada recurso debe tener una llamada previa y, después de su nota, un párrafo sustantivo que interprete relaciones, consecuencias o límites y enlace con el argumento siguiente.
9. Impide las secuencias `recurso -> preguntas`, `recurso -> recurso` y `recurso -> nuevo apartado` cuando entre ambos no exista análisis y transición. Las preguntas de reflexión deben aparecer después del cierre analítico de la sección, no como sustituto de ese cierre.

### Validación final

- la voz autoral es estable
- no hay capítulos que parezcan de otra obra
- los bloques avanzan sin repetir el mismo contenido
- no existen rachas involuntarias de párrafos breves ni capítulos claramente subdesarrollados
- la extensión responde a la función editorial de cada bloque
- ninguna tabla o figura queda sin análisis posterior ni se yuxtapone directamente con preguntas, otro recurso o un encabezado
- el análisis posterior no repite el título o las celdas: explica al menos una relación relevante y su implicación para el hilo argumental
- el lector percibe continuidad real

### Referencias de apoyo

- Para continuidad de obras largas: lee [references/continuidad-de-manuscrito.md](../../gestor-continuidad-libro/references/continuidad-de-manuscrito.md).

## Recursos incluidos

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/continuidad-de-manuscrito.md`](../../gestor-continuidad-libro/references/continuidad-de-manuscrito.md) | Continuidad de manuscrito |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../gestor-continuidad-libro/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`gestor-continuidad-libro/SKILL.md`](../../gestor-continuidad-libro/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
