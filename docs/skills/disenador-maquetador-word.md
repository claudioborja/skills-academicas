# Diseñador y maquetador de libros en Word

Diseña y maqueta libros profesionales en Microsoft Word mediante estilos, secciones, campos y objetos nativos editables. Usar cuando el usuario necesite transformar un manuscrito en un DOCX con identidad visual, jerarquía tipográfica, páginas preliminares, aperturas de capítulo, tablas, figuras, encabezados, folios y composición resistente a futuras adiciones o eliminaciones. No sustituye la corrección del contenido ni la validación académica final.

## Ejemplo de uso

```text
Usa $disenador-maquetador-word para diseñar y maquetar este libro como un DOCX profesional, editable y preparado para futuras revisiones.
```

## Guía operativa

### Resultado

Entrega el libro en un archivo `.docx` editable y estable. Su jerarquía visual debe mantenerse y adaptarse cuando se agreguen, quiten o reubiquen párrafos, tablas, figuras o capítulos.

Word es el formato de publicación. Puedes crear temporalmente un PDF o imágenes para inspeccionar las páginas, pero no los incluyas entre los entregables a menos que el usuario lo solicite.

### Frontera

Esta skill define la dirección visual y la composición del libro en Word:

- formato de página, caja de texto, márgenes y secciones;
- sistema tipográfico y estilos jerárquicos;
- preliminares, aperturas de capítulo, encabezados y folios;
- ritmo de página, blancos, cortes y relación entre texto y recursos;
- navegación, campos, referencias cruzadas y editabilidad;
- inspección visual y corrección de la maqueta.

No reescribas el contenido, alteres datos o citas ni inventes recursos para equilibrar páginas. Cuando haga falta trabajo especializado, deriva las imágenes a `$gestor-imagenes-academicas-libros`, las tablas y figuras a `$gestor-tablas-figuras-pies`, las ecuaciones a `$gestor-ecuaciones-academicas` y el código a `$gestor-codigo-tecnico-editorial`. Al terminar el diseño, `$maquetacion-academica-preentrega` comprueba los requisitos académicos, institucionales y de entrega sin sustituir la dirección visual aprobada.

### Principios no negociables

- Construir la apariencia con estilos de Word y propiedades de sección, no con formato manual repetido.
- Mantener texto, tablas, ecuaciones, títulos, pies y referencias como objetos editables.
- No simular alineación con espacios, tabulaciones repetidas, párrafos vacíos o saltos de línea acumulados.
- Usar saltos de página y de sección solo cuando tengan una función editorial estable.
- Evitar cuadros de texto, objetos flotantes y anclajes frágiles cuando el mismo resultado sea posible dentro del flujo del documento.
- Usar campos automáticos para índice, numeración, encabezados, folios y referencias cruzadas cuando Word los admita.
- Conservar originales y trabajar sobre una copia o una salida nueva. No sobrescribir el único manuscrito editable sin autorización expresa.
- No afirmar que la maqueta está terminada sin renderizarla e inspeccionar páginas representativas y zonas afectadas.

### Entradas y decisiones

Antes de diseñar, identifica:

- manuscrito y formato de origen;
- plantilla editorial o identidad visual existente;
- tamaño de página, destino de lectura o impresión y márgenes exigidos;
- lector, género, tono y densidad esperada;
- preliminares, capítulos, anexos y otros tipos de sección;
- familias tipográficas disponibles y autorizadas;
- reglas institucionales o de la editorial;
- tablas, figuras, ecuaciones y código que deban permanecer editables.

Si una decisión pendiente impide avanzar, pregunta únicamente por esa información. Cuando no haya una identidad visual definida, propone un sistema sobrio acorde con el género y registra las tipografías, tamaños, colores, espaciados y supuestos. Consulta [dirección visual y perfiles](../../disenador-maquetador-word/references/direccion-visual-y-perfiles.md) para crear o reconstruir el sistema.

### Flujo de trabajo

#### 1. Diagnóstico

Inspeccionar estructura, estilos, secciones, campos, tablas, imágenes, notas, ecuaciones, encabezados y pies del documento. Distinguir contenido real de residuos de edición. Si el origen no es DOCX, coordinar su conversión sin perder jerarquía ni objetos editables.

#### 2. Propuesta visual

Definir una sola dirección coherente: formato, caja tipográfica, familias y funciones, escala de títulos, paleta, tratamiento de aperturas, encabezados, tablas, figuras, citas y elementos destacados. No mezclar perfiles decorativos por capítulo.

En libros extensos o cuando la dirección visual sea nueva, preparar primero una muestra representativa que incluya apertura de capítulo, página de texto, una página con recurso visual y una página final o bibliográfica. Aplicar al conjunto después de revisar esa muestra, salvo que el usuario pida ejecución directa.

#### 3. Arquitectura editable

Construir o depurar el sistema de estilos antes de ajustar páginas individuales. Usar nombres funcionales y una jerarquía inequívoca. Configurar secciones, encabezados, pies, numeración, tabla de contenido, leyendas y referencias según [arquitectura DOCX editable](../../disenador-maquetador-word/references/arquitectura-docx-editable.md).

#### 4. Composición

Aplicar el sistema a todo el libro. Resolver aperturas, blancos, viudas, huérfanas, títulos aislados, tablas partidas, figuras separadas de sus leyendas y cambios de sección. Preferir reglas de estilo como `mantener con el siguiente`, control de viudas y huérfanas y saltos anteriores a correcciones locales frágiles.

No forzar una página visualmente llena. El blanco puede cumplir una función jerárquica; debe ser intencional y consistente, no el resultado de párrafos vacíos.

#### 5. Inspección visual

Renderizar una copia temporal del DOCX y revisar el libro como páginas. El renderizado es un instrumento de control, no un cambio de formato del entregable. Seguir [control de calidad visual](../../disenador-maquetador-word/references/control-calidad-visual.md), corregir la fuente DOCX y volver a renderizar las páginas afectadas.

#### 6. Prueba de mantenimiento

Antes del cierre, comprobar en una copia que el documento resiste al menos estas operaciones:

1. agregar y quitar un párrafo de cuerpo;
2. insertar un subtítulo dentro de un capítulo;
3. desplazar una figura o tabla;
4. actualizar índice, numeración, leyendas y referencias cruzadas;
5. añadir o retirar páginas sin romper encabezados, folios ni aperturas.

Revertir los cambios de prueba o ejecutarlos sobre una copia desechable. Corregir la arquitectura si el ajuste exige reparaciones manuales página por página.

### Entrega

Entregar como mínimo:

- el `.docx` diseñado, editable y sin marcas de trabajo;
- una nota breve con el sistema visual aplicado, fuentes necesarias y campos que deben actualizarse en Word;
- pendientes reales, si existen, separados del contenido del libro.

No entregar obligatoriamente PDF, TXT ni imágenes de páginas. No bloquear el documento, convertir texto en curvas, rasterizar tablas o ecuaciones ni acoplar objetos editables para preservar una apariencia fija.

### Criterios de cierre

- La jerarquía se reconoce sin depender únicamente del color.
- Todos los elementos repetidos usan estilos o campos, no formato manual disperso.
- El índice, los folios, las leyendas y las referencias pueden actualizarse.
- Encabezados y pies respetan cambios de parte, capítulo y preliminares.
- Tablas, figuras, ecuaciones y código conservan editabilidad y llamadas correctas.
- No hay títulos, leyendas o primeras líneas aisladas por cortes evitables.
- La tipografía utilizada está disponible o incluye sustituciones documentadas.
- El documento puede crecer o reducirse sin perder su sistema visual.
- La inspección renderizada no muestra desbordes, recortes, solapamientos ni páginas accidentales.
- El entregable principal es un DOCX limpio y preparado para futuras revisiones.

## Recursos incluidos

### Referencias

| Recurso | Función |
| --- | --- |
| [`references/arquitectura-docx-editable.md`](../../disenador-maquetador-word/references/arquitectura-docx-editable.md) | Arquitectura de un DOCX editable |
| [`references/control-calidad-visual.md`](../../disenador-maquetador-word/references/control-calidad-visual.md) | Control de calidad visual en Word |
| [`references/direccion-visual-y-perfiles.md`](../../disenador-maquetador-word/references/direccion-visual-y-perfiles.md) | Dirección visual y perfiles para libros en Word |

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../disenador-maquetador-word/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`disenador-maquetador-word/SKILL.md`](../../disenador-maquetador-word/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
