# Perfil de requisitos de una revista

Consulta las instrucciones para autores del tipo de artículo elegido. Prepara un archivo JSON con los requisitos comprobables y conserva el enlace y la fecha de consulta en las notas de la revisión. El perfil admite estas tres claves opcionales y requiere al menos una comprobación.

| Clave | Valor |
| --- | --- |
| `secciones` | Lista con las comprobaciones de presencia exigidas. Claves admitidas: `titulo`, `resumen`, `palabras_clave`, `introduccion`, `metodos`, `resultados`, `discusion`, `conclusiones`, `referencias`, `limitaciones`, `conflicto_interes`. |
| `resumen_max_palabras` | Entero positivo. El informe muestra el límite y deja la comprobación pendiente. El recuento se verifica con el manuscrito y los criterios de la revista. |
| `revision_manual` | Lista de requisitos de una línea, como verificar el anonimato del archivo Word o comprobar que se adjuntaron los suplementos indicados. |

Este perfil ilustrativo corresponde a una revista que admite conclusiones integradas en la discusión.

```json
{
  "secciones": ["resumen", "metodos", "resultados", "discusion", "referencias"],
  "resumen_max_palabras": 250,
  "revision_manual": ["Comprobar el anonimato del manuscrito", "Verificar los archivos suplementarios solicitados"]
}
```

Desde el chat, puedes pedir a `$editor-en-jefe` o a `$auditor-articulo-imryd` que revise el manuscrito según las instrucciones de la revista que le compartas. Si ya tienes el perfil JSON, adjúntalo con el manuscrito.

El auditor ejecuta la herramienta desde la raíz de la colección.

```sh
python3 editor-en-jefe/scripts/ejecutar.py auditor-articulo-imryd/scripts/check_envio_revista.py articulo.md --perfil revista.json --out envio.md --json-out envio.json
```

El informe distingue `ok`, `revisar` y `pendiente`. Confirma las coincidencias y los requisitos pendientes con el manuscrito y las instrucciones de la revista. Si omites `--perfil`, se aplica la lista general.
