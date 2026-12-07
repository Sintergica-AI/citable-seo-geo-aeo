# Checklist GEO (Generative Engine Optimization)

Objetivo: que los asistentes de IA (ChatGPT, Claude, Perplexity, Gemini, Copilot, AI Overviews de Google) entiendan quién eres, confíen en lo que dices y te citen como fuente.

## 1. Acceso de los rastreadores de IA
Revisa `robots.txt` con `scripts/auditar.py robots <dominio>`. Decide con quien es dueño del sitio qué permitir; distingue búsqueda (te cita y enlaza) de entrenamiento.

| User-agent | Empresa | Uso |
|---|---|---|
| `OAI-SearchBot` | OpenAI | Búsqueda de ChatGPT (citas) |
| `ChatGPT-User` | OpenAI | Visitas que pide un usuario en ChatGPT |
| `GPTBot` | OpenAI | Entrenamiento |
| `Claude-SearchBot` | Anthropic | Búsqueda de Claude |
| `Claude-User` | Anthropic | Visitas que pide un usuario en Claude |
| `ClaudeBot` | Anthropic | Entrenamiento |
| `PerplexityBot` | Perplexity | Índice de Perplexity |
| `Perplexity-User` | Perplexity | Visitas que pide un usuario |
| `Google-Extended` | Google | Token que controla el uso en Gemini y entrenamiento; **no** afecta a AI Overviews, que usa `Googlebot` |
| `Applebot-Extended` | Apple | Uso en modelos de Apple |
| `Bingbot` | Microsoft | Búsqueda de Bing y Copilot |
| `CCBot` | Common Crawl | Conjunto de datos abierto usado por muchos modelos |

- [ ] Los bots de búsqueda y de usuario están permitidos si se quiere aparecer en respuestas.
- [ ] No hay bloqueo por firewall, CDN o protección anti-bots que contradiga `robots.txt` (revisa las reglas del proveedor, p. ej. Cloudflare o Vercel).
- [ ] El contenido está en el HTML del servidor: muchos rastreadores de IA no ejecutan JavaScript.

## 2. Entidad clara y consistente
- [ ] Nombre de la empresa, producto y personas escritos igual en todo el sitio, metadatos, esquema y perfiles externos.
- [ ] Una frase de definición canónica («X es…») en la home, en Nosotros y en `Organization.description`, sin variaciones que se contradigan.
- [ ] `Organization` con `name`, `url`, `logo`, `description`, `foundingDate`, `address`, `contactPoint` y `sameAs` (LinkedIn, GitHub, Hugging Face, Wikidata, Crunchbase…).
- [ ] Productos con su propio `Product` o `SoftwareApplication` y relación con la organización (`brand`, `provider` o `publisher`).
- [ ] Perfiles externos actualizados y con la misma descripción: son las fuentes con las que los modelos cruzan datos.

## 3. Contenido citable
- [ ] Cada afirmación importante cabe en una frase autosuficiente que se puede copiar sin perder sentido (sin «como dijimos arriba», «esto», «lo anterior»).
- [ ] Datos con número, unidad, fecha y fuente: «En 2025, 46 % de… (Fuente, año)». Las fuentes en enlace a su documento original.
- [ ] Definiciones, comparaciones y pasos en el formato del checklist AEO: los modelos extraen mejor listas, tablas y respuestas cortas bajo un encabezado de pregunta.
- [ ] Contenido propio que otros no tienen: casos, metodología, datos de primera mano, glosarios del sector. Es lo que hace que te citen a ti y no a un agregador.
- [ ] Fecha de publicación y de actualización visibles y en el esquema (`datePublished`, `dateModified`).
- [ ] Autor o responsable con nombre y página propia en artículos.

## 4. llms.txt
Propuesta de llmstxt.org: un Markdown en `/llms.txt` que resume el sitio para modelos. Su adopción por los grandes asistentes no está confirmada; es barato de mantener, así que se recomienda sin prometer efecto.

- [ ] Empieza con `# Nombre` y un párrafo de resumen.
- [ ] Secciones `##` con listas de enlaces absolutos y una línea de descripción por enlace.
- [ ] Coherente con el sitio: mismos nombres, mismos productos, sin estados, precios o cifras que la web ya no dice. **Es el error más común**: se escribe una vez y se queda viejo.
- [ ] Opcional: `/llms-full.txt` con el texto completo de las páginas clave.

## 5. Autoridad fuera del sitio
- [ ] Menciones en medios, directorios del sector, asociaciones y universidades, con el nombre exacto de la entidad.
- [ ] Ficha de Google Business Profile si hay sede física.
- [ ] Respuesta coherente en reseñas y foros donde se habla de la marca.

## 6. Medición
- [ ] Pregunta a varios asistentes por la consulta principal y por la marca («¿qué es X?», «mejores opciones para Y en Z»). Anota si apareces, con qué descripción y qué fuente citan. Repite tras cada cambio importante.
- [ ] En analítica, segmenta el tráfico de referencia de `chatgpt.com`, `perplexity.ai`, `claude.ai`, `gemini.google.com`, `copilot.microsoft.com`.
- [ ] Si la descripción que dan los asistentes está mal, rastrea de qué fuente la toman y corrígela ahí.
