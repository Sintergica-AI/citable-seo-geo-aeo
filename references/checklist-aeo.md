# Checklist AEO (Answer Engine Optimization)

Objetivo: que la página sea la respuesta que un buscador o asistente de voz toma tal cual para una pregunta concreta.

## 1. Encuentra las preguntas
- [ ] Reúne las preguntas reales: «Otras preguntas de los usuarios» de Google, autocompletado, Search Console (consultas que ya traen impresiones), preguntas de ventas y soporte, foros del sector.
- [ ] Agrúpalas por intención y asigna cada grupo a una sola página.
- [ ] Prioriza las que tienen respuesta corta y verificable (qué es, cuánto tarda, cómo se hace, cuál conviene, diferencia entre A y B).

## 2. Estructura de pregunta y respuesta
- [ ] La pregunta va en un H2 o H3, redactada como la escribe la gente.
- [ ] La respuesta directa va justo debajo, en 40 a 60 palabras, autosuficiente (se entiende sin leer lo anterior).
- [ ] Después de la respuesta corta, el desarrollo: matices, ejemplo, enlace a más detalle.
- [ ] La respuesta empieza con el sujeto: «X es…», «Se tarda…», «Para hacer X…».

## 3. Formato según el tipo de respuesta
| Tipo de pregunta | Formato |
|---|---|
| Definición («qué es») | Párrafo de una o dos frases |
| Pasos («cómo») | Lista ordenada `<ol>`, un verbo por paso |
| Opciones o requisitos | Lista `<ul>` |
| Comparación («A vs B», «cuál conviene») | Tabla HTML `<table>` con `<th>` |
| Cifra o plazo | Frase con el dato y su fuente |

- [ ] Tablas y listas en HTML semántico, no como imagen ni dibujadas con `<div>`.

## 4. Sección de preguntas frecuentes
- [ ] De 3 a 8 preguntas por página, específicas de esa página (no las mismas en todo el sitio).
- [ ] Visibles en la página (si van en acordeón, el texto está en el DOM inicial).
- [ ] Marcadas con `FAQPage` y con el mismo texto que se ve.
- [ ] Nota: desde 2023 Google solo muestra el resultado enriquecido de FAQ a sitios de gobierno y salud muy reconocidos. El marcado se mantiene porque ayuda a buscadores y modelos a separar preguntas y respuestas, no por el fragmento visual.

## 5. Voz y respuesta hablada
- [ ] Frases que se entienden leídas en voz alta, sin depender de una tabla o imagen.
- [ ] Datos de contacto, horario y ubicación consistentes y marcados (`Organization`, `LocalBusiness`) si aplica.

## 6. Verificación
- [ ] Busca la pregunta en Google y en un asistente: ¿qué fuente responde hoy y en qué formato? Iguala o mejora ese formato.
- [ ] Revisa en Search Console si la página gana impresiones por las consultas en forma de pregunta tras la reindexación.
