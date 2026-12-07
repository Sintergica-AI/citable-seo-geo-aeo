# Checklist SEO

## Técnico

### Rastreo e indexación
- [ ] La URL responde 200 (no 3xx en cadena, no 404/5xx). Las redirecciones son 301 y de un solo salto.
- [ ] Sin `noindex` accidental en `<meta name="robots">` ni en la cabecera `X-Robots-Tag`.
- [ ] `robots.txt` no bloquea la ruta ni los recursos (CSS, JS, imágenes) que se necesitan para renderizarla.
- [ ] `robots.txt` declara `Sitemap:` con URL absoluta.
- [ ] La URL está en el sitemap, con la misma forma que el canonical (protocolo, `www`, barra final).
- [ ] El sitemap no incluye URL con `noindex`, redirigidas ni rotas.
- [ ] `<link rel="canonical">` absoluto, autorreferente salvo que sea duplicado a propósito.
- [ ] Una sola versión del dominio (con o sin `www`, solo HTTPS); las demás redirigen.

### Renderizado
- [ ] El contenido principal (titular, texto, enlaces, FAQ) está en el HTML que entrega el servidor, no solo después de ejecutar JS. Prueba: `curl` o el script `auditar.py` y busca el texto.
- [ ] Los enlaces internos son `<a href>` reales, no `onClick`.
- [ ] Las pestañas, acordeones y carruseles tienen su contenido en el DOM inicial.

### Multilingüe
- [ ] `hreflang` en cada idioma, recíproco (A apunta a B y B a A) y con autorreferencia.
- [ ] `x-default` apunta a la versión por defecto.
- [ ] Códigos válidos (`es`, `en`, `pt-BR`), no inventados.
- [ ] `<html lang>` coincide con el idioma de la página.
- [ ] No hay redirección automática por idioma del navegador que impida a los bots ver cada versión.

### Rendimiento (Core Web Vitals, percentil 75 de usuarios reales)
- [ ] LCP ≤ 2.5 s: imagen principal con prioridad, sin lazy load en el primer pantallazo, tamaños explícitos.
- [ ] INP ≤ 200 ms: poco JS en el hilo principal, hidratación diferida donde se pueda.
- [ ] CLS ≤ 0.1: `width`/`height` o `aspect-ratio` en imágenes y medios, fuentes con `font-display` y tamaños de respaldo.
- [ ] Imágenes en WebP o AVIF con `srcset`/`sizes`.

### Móvil y accesibilidad (también son señales)
- [ ] `<meta name="viewport" content="width=device-width, initial-scale=1">`.
- [ ] Texto legible sin zoom, objetivos táctiles amplios, sin scroll horizontal.
- [ ] Contraste AA, `alt` en imágenes informativas, `alt=""` en decorativas.

## On-page

### Título (`<title>`)
- [ ] Único en el sitio.
- [ ] Unos 50 a 60 caracteres; la consulta principal al inicio; la marca al final si cabe.
- [ ] Describe lo que hay en la página, sin listas de palabras clave.

### Metadescripción
- [ ] Única, unos 120 a 160 caracteres.
- [ ] Dice qué obtiene la persona y por qué hacer clic. Puede no mostrarse tal cual: Google la reescribe si no encaja con la consulta.

### Encabezados
- [ ] Un solo H1, que se entiende sin contexto y coincide en intención con el título.
- [ ] H2/H3 en orden, sin saltos de nivel, y que funcionen como índice de la página.
- [ ] Los encabezados de pregunta se escriben como la gente pregunta (ver checklist AEO).

### Contenido
- [ ] Responde la intención de la consulta mejor que lo que hoy aparece en los resultados.
- [ ] Términos relacionados y sinónimos naturales, sin repetir la misma frase.
- [ ] Fecha de actualización visible en contenido que caduca (guías, precios, normativa).
- [ ] Autor o responsable identificable en artículos (E-E-A-T: experiencia, pericia, autoridad, confianza).

### Enlaces
- [ ] Cada página importante recibe enlaces internos desde páginas relacionadas, con texto ancla descriptivo (no «aquí»).
- [ ] Sin páginas huérfanas.
- [ ] Enlaces externos a fuentes primarias cuando se cita un dato.
- [ ] Migas de pan visibles y con `BreadcrumbList`.

### URL
- [ ] Cortas, legibles, en el idioma de la página, con guiones, sin parámetros innecesarios.

### Redes (Open Graph y X)
- [ ] `og:title`, `og:description`, `og:image` (1200×630), `og:url`, `og:type`, `og:locale`.
- [ ] `twitter:card` = `summary_large_image`.
