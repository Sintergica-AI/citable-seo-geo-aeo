---
name: citable-seo-geo-aeo
description: Citable. Audita y optimiza sitios web para buscadores (SEO), respuestas directas y fragmentos destacados (AEO) y asistentes de IA que citan fuentes como ChatGPT, Claude, Perplexity y Gemini (GEO). Úsala al optimizar SEO, GEO o AEO, revisar metadatos, schema.org, sitemap, robots.txt o llms.txt, o cuando una página no aparece en Google o en ChatGPT.
license: Apache-2.0
metadata:
  version: "2.0.0"
  author: Sintérgica AI
  repository: https://github.com/Sintergica-AI/citable-seo-geo-aeo
---

# Citable: optimización SEO, AEO y GEO

> Que te encuentren y te citen.

Proceso para que una página la encuentren los buscadores (SEO), la usen como respuesta directa (AEO) y la citen los asistentes de IA (GEO). Las tres capas comparten base: si el SEO técnico falla, lo demás no sirve.

| Capa | Pregunta que responde | Señal de éxito |
|---|---|---|
| SEO | ¿Google y Bing pueden rastrear, entender e indexar la página? | Indexada, con título y fragmento correctos, posición por sus consultas |
| AEO | ¿La página da una respuesta directa y estructurada a una pregunta concreta? | Fragmento destacado, «Otras preguntas», respuesta de voz |
| GEO | ¿Un modelo de IA puede leerla, confiar en ella y citarla? | Aparece como fuente en ChatGPT, Perplexity, Claude, AI Overviews |

## Antes de empezar

1. **Lee las reglas del proyecto.** Antes de tocar nada, busca y lee lo que exista de esto:
   - Instrucciones para agentes: `CLAUDE.md`, `AGENTS.md` y sus variantes por carpeta (p. ej. `design/AGENTS-design.md`), `.cursorrules`, `.github/copilot-instructions.md`.
   - Guías de marca y de voz: brandbook, manual de identidad, `design.md` o sistema de diseño, guía de tono, línea de comunicación («qué se dice y qué no»), glosario de nombres de producto.
   - Documentos de contenido aprobado: catálogo, fichas de producto, casos y cifras autorizadas.

   Esas reglas mandan sobre esta skill. Si prohíben publicar precios, cifras, nombres de clientes o ciertas palabras, no los agregues aunque mejoren el SEO, y escribe títulos, descripciones y respuestas con la voz y los nombres que marcan. Si no hay ninguno de esos documentos, pregunta a quien lo pidió por las restricciones antes de redactar. Nunca inventes datos, cifras, reseñas, autores ni fechas para «dar autoridad».
2. **Define el alcance** con quien lo pide: sitio completo, una sección o una página; solo auditar o también corregir. Si no lo dice, audita primero y propone cambios antes de editar.
3. **Identifica el stack** y dónde vive cada pieza: metadatos (p. ej. `generateMetadata` en Next.js, `<head>` en HTML, plugin en WordPress), sitemap, robots, datos estructurados, i18n. Corrige en la fuente, no en el HTML generado.

## Proceso

### Fase 1 · Inventario

- Lista las URL del alcance (sitemap, rutas del framework o rastreo).
- Por cada URL, ejecuta el script de auditoría para tener datos y no impresiones. Está en `scripts/auditar.py`, en la misma carpeta que este `SKILL.md` (sustituye `<skill>` por esa ruta, p. ej. `~/.agents/skills/citable-seo-geo-aeo`). Necesita Python 3 y nada más:
  ```bash
  python3 <skill>/scripts/auditar.py pagina <url-o-archivo.html>
  python3 <skill>/scripts/auditar.py robots <dominio>
  ```
  Si no puedes ejecutar comandos, revisa a mano con los checklists. Si hay servidor de desarrollo, audita la versión local renderizada además de producción.
- Para cada página, anota la **consulta principal** (qué escribiría o preguntaría alguien para llegar aquí) y la **intención** (informativa, comparativa, transaccional, de marca).

### Fase 2 · SEO técnico

Revisa `references/checklist-seo.md`, sección técnica. Lo mínimo: indexable (sin `noindex` accidental, código 200, canonical correcto), en el sitemap, permitido en robots, hreflang recíproco si hay varios idiomas, contenido presente en el HTML del servidor y Core Web Vitals en rango.

### Fase 3 · SEO on-page

`references/checklist-seo.md`, sección on-page: título único con la consulta principal, metadescripción que invite al clic, un solo H1, jerarquía de encabezados, enlaces internos con texto descriptivo, imágenes con `alt` y tamaño, Open Graph.

### Fase 4 · AEO

`references/checklist-aeo.md`. Convierte las preguntas reales del público en encabezados H2/H3 y respóndelas en las primeras 40 a 60 palabras debajo de cada uno. Usa listas para pasos, tablas HTML para comparaciones y `FAQPage` en el esquema cuando la página tenga preguntas visibles.

### Fase 5 · GEO

`references/checklist-geo.md`. Que la entidad (empresa, producto, persona) esté definida igual en todo el sitio, que cada afirmación importante sea citable en una frase autosuficiente, con fuente cuando sea un dato, que los rastreadores de IA tengan acceso y que exista un `llms.txt` coherente con el sitio.

### Fase 6 · Datos estructurados

`references/schema-plantillas.md`. Un tipo principal por página (Organization, Product o SoftwareApplication, Service, Article, FAQPage, BreadcrumbList, Event) y nunca marcado que no corresponda a contenido visible. Valida el JSON-LD con el script (sección «JSON-LD») y, si hay red, con el Rich Results Test de Google o validator.schema.org.

### Fase 7 · Informe

Entrega el informe con `references/informe-plantilla.md`: hallazgos por prioridad (crítico, importante, oportunidad), cada uno con evidencia (URL, línea o salida del script), por qué importa y la corrección concreta. Sin promesas de posiciones ni de tráfico.

### Fase 8 · Corregir y verificar

Solo con el visto bueno de quien lo pidió:

1. Corrige en la fuente (componentes, diccionarios de i18n, configuración del CMS), en todos los idiomas a la vez.
2. Respeta las reglas de `CLAUDE.md`, `AGENTS.md` y las guías de marca en cada texto nuevo (títulos, descripciones, respuestas de FAQ).
3. Vuelve a ejecutar el script sobre cada URL tocada y compara con la Fase 1.
4. Compila o ejecuta las pruebas del proyecto si existen.
5. Resume qué cambió y qué queda fuera (lo que requiere Search Console, backlinks o tiempo de reindexación).

## Reglas

- **Escribe para personas.** Nada de relleno de palabras clave, texto oculto, páginas puerta ni contenido generado en masa sin revisión.
- **Una página, una intención.** Si dos páginas compiten por la misma consulta, propón fusionar, diferenciar o canonicalizar.
- **Contenido verificable.** Cada cifra lleva su fuente; cada afirmación sobre el producto debe poder sostenerse.
- **No rompas URL.** Si cambias una ruta, deja redirección 301 y actualiza enlaces internos y sitemap.
- **Igual en todos los idiomas.** Un cambio de metadatos o esquema en un idioma se replica en los demás.
- **Sé honesto sobre lo incierto.** `llms.txt` es una propuesta sin adopción garantizada; los resultados enriquecidos de FAQ y HowTo están muy restringidos en Google. Recomiéndalos por su valor para la lectura de máquinas, no prometiendo un resultado.

## Referencias

- `references/checklist-seo.md`: técnico y on-page.
- `references/checklist-aeo.md`: preguntas, respuestas directas, formato.
- `references/checklist-geo.md`: entidades, citabilidad, rastreadores de IA, llms.txt.
- `references/schema-plantillas.md`: JSON-LD listo para adaptar.
- `references/informe-plantilla.md`: formato del entregable.
- `scripts/auditar.py`: auditoría de página y de robots.txt, solo biblioteca estándar de Python 3.
