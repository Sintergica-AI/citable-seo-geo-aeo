# seo-geo-aeo

Skill para Claude que audita y optimiza sitios web en tres capas:

- **SEO**: que Google y Bing rastreen, entiendan e indexen cada página.
- **AEO** (Answer Engine Optimization): que la página sea la respuesta directa a una pregunta, en fragmentos destacados y asistentes de voz.
- **GEO** (Generative Engine Optimization): que ChatGPT, Claude, Perplexity, Gemini y AI Overviews la lean, confíen en ella y la citen.

Funciona con cualquier stack (Next.js, Astro, WordPress, HTML estático) y en cualquier idioma. Antes de redactar, lee las reglas del proyecto (`CLAUDE.md`, `AGENTS.md`, guías de marca y de voz) y las respeta.

## Qué incluye

| Archivo | Contenido |
|---|---|
| `SKILL.md` | Proceso en 8 fases: inventario, SEO técnico, on-page, AEO, GEO, datos estructurados, informe, corrección y verificación |
| `references/checklist-seo.md` | Rastreo, indexación, renderizado, hreflang, Core Web Vitals, títulos, encabezados, enlaces |
| `references/checklist-aeo.md` | Preguntas reales, respuestas de 40 a 60 palabras, formato por tipo de pregunta, FAQ |
| `references/checklist-geo.md` | Rastreadores de IA, entidad consistente, contenido citable, `llms.txt`, medición |
| `references/schema-plantillas.md` | JSON-LD listo para adaptar: Organization, WebSite, SoftwareApplication, Service, FAQPage, BreadcrumbList, BlogPosting, Event |
| `references/informe-plantilla.md` | Formato del entregable por prioridad (crítico, importante, oportunidad) |
| `scripts/auditar.py` | Auditoría automática de una página y de `robots.txt` / `llms.txt`. Python 3, sin dependencias |

## Instalación

### Claude Code, para todos tus proyectos
```bash
git clone https://github.com/Sintergica-AI/seo-geo-aeo.git ~/.claude/skills/seo-geo-aeo
```

### Claude Code, solo en un proyecto
```bash
git clone https://github.com/Sintergica-AI/seo-geo-aeo.git .claude/skills/seo-geo-aeo
```

### Claude.ai o Claude Desktop
Descarga el repositorio como ZIP (Code → Download ZIP) y súbelo en Ajustes → Capacidades → Skills.

## Uso

Pídelo con tus palabras («optimiza el SEO de /precios», «¿por qué no salimos en ChatGPT?», «audita el schema del sitio») o invócala con `/seo-geo-aeo`.

El script también se usa solo:
```bash
python3 scripts/auditar.py pagina https://ejemplo.com/
python3 scripts/auditar.py pagina ./out/index.html
python3 scripts/auditar.py robots ejemplo.com
python3 scripts/auditar.py pagina https://ejemplo.com/ --json
```

## Actualizar
```bash
git -C ~/.claude/skills/seo-geo-aeo pull
```

## Licencia
MIT. Hecha por [Sintérgica AI](https://www.sintergica.ai).
