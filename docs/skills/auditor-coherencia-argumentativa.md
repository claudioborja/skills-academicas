# Auditor De Coherencia Argumentativa

Úsalo cuando el usuario necesite revisar si un texto tiene continuidad lógica, tesis clara, transiciones válidas, conclusiones derivadas del desarrollo y ausencia de contradicciones, repeticiones conceptuales o saltos argumentativos.

## Ejemplo de uso

```text
Usa $auditor-coherencia-argumentativa para revisar la solidez lógica y estructural de este texto.
```

## Guía operativa

### Objetivo

Esta skill revisa cómo se sostiene el argumento a lo largo del texto. Busca quiebres lógicos, conceptos desordenados, repeticiones, una tesis poco definida y conclusiones que el desarrollo no respalda.

### Cuándo usarlo

- antes de cerrar un capítulo o manuscrito
- cuando el texto “suena bien” pero no termina de convencer
- cuando hay repeticiones o secciones que parecen desconectadas
- cuando el usuario necesita una lectura crítica de fondo

### Flujo de trabajo

1. Delimita la tesis, el propósito y el recorrido argumental.
2. Comprueba cómo se enlazan párrafos, apartados y conclusiones.
3. Localiza saltos lógicos, contradicciones y razonamientos circulares.
4. Señala repeticiones y pasajes que no desarrollan su función.
5. Propón ajustes de estructura o argumento que atiendan esos problemas.

### Salida esperada

- hallazgos priorizados
- explicación breve del problema
- sugerencia concreta de corrección

### Validación final

- la tesis es visible
- cada bloque contribuye al propósito global
- no hay afirmaciones importantes sin preparación argumentativa
- las conclusiones derivan del desarrollo

## Recursos incluidos

### Configuración de interfaz

| Recurso | Función |
| --- | --- |
| [`agents/openai.yaml`](../../auditor-coherencia-argumentativa/agents/openai.yaml) | Metadatos de interfaz e invocación de la skill. |

## Fuente normativa

Esta ficha se genera desde [`auditor-coherencia-argumentativa/SKILL.md`](../../auditor-coherencia-argumentativa/SKILL.md), que permanece como contrato normativo. Regenera la ficha después de modificar ese archivo.
