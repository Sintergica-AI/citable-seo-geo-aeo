# Citable

**Que te encuentren y te citen.** `citable-seo-geo-aeo` es una skill para agentes de IA que audita y optimiza sitios web en tres capas:

- **SEO**: que Google y Bing rastreen, entiendan e indexen cada página.
- **AEO** (Answer Engine Optimization): que la página sea la respuesta directa a una pregunta, en fragmentos destacados y asistentes de voz.
- **GEO** (Generative Engine Optimization): que ChatGPT, Claude, Perplexity, Gemini y AI Overviews la lean, confíen en ella y la citen.

Sigue el formato abierto de skills (una carpeta con `SKILL.md`, `references/` y `scripts/`), así que funciona con Kaná, Claude Code, Codex, Gemini CLI, Grok CLI, Hermes, Cursor, OpenCode y cualquier agente que lea ese formato. Funciona con cualquier stack (Next.js, Astro, WordPress, HTML estático) y en cualquier idioma. Antes de redactar, lee las reglas del proyecto (`CLAUDE.md`, `AGENTS.md`, guías de marca y de voz) y las respeta.

## Instalación

### Para todos tus agentes (recomendado)
```bash
git clone https://github.com/Sintergica-AI/citable-seo-geo-aeo.git /tmp/citable-seo-geo-aeo && /tmp/citable-seo-geo-aeo/install.sh
```

El instalador deja la skill en `~/.agents/skills/citable-seo-geo-aeo` y crea un enlace en la carpeta de cada agente que tengas instalado:

| Agente | Dónde la encuentra |
|---|---|
| Kaná (Lattice) | En su carpeta de skills y en la de cada perfil (enlace) |
| Codex | `~/.agents/skills/` |
| Grok CLI | `~/.agents/skills/` (también lee `~/.claude/skills/`) |
| Claude Code | `~/.claude/skills/` (enlace) |
| Gemini CLI | `~/.gemini/skills/` (enlace) |
| Hermes | `~/.hermes/skills/` (enlace) |
| Cursor | `~/.cursor/skills/` (enlace) |
| OpenCode | `~/.config/opencode/skills/` (enlace) |

Opciones:
- `--project [carpeta]`: instala en un proyecto (`.agents/skills/` más enlaces en `.claude/`, `.gemini/` y `.cursor/` si existen) para versionarla con el repo y que la tenga todo el equipo.
- `--all`: crea los enlaces aunque el agente todavía no esté instalado.

En Windows, ejecútalo desde Git Bash o WSL, o copia la carpeta a mano en la ruta de tu agente.

### Con el gestor `skills`
Si usas el gestor de skills por npm, también puedes instalarla con:
```bash
npx skills add Sintergica-AI/citable-seo-geo-aeo
```

### Claude.ai o Claude Desktop
Descarga el repositorio como ZIP (Code → Download ZIP) y súbelo en Ajustes → Capacidades → Skills.

### Agentes sin soporte de skills
Agrega este bloque al archivo de instrucciones que lea tu agente (`AGENTS.md`, `GEMINI.md`, `.cursorrules`, `.github/copilot-instructions.md`, prompt de sistema), con la ruta de tu instalación:

```markdown
## SEO, AEO y GEO
Cuando la tarea sea optimizar o auditar SEO, AEO o GEO, metadatos, schema.org,
sitemap, robots.txt o llms.txt, lee ~/.agents/skills/citable-seo-geo-aeo/SKILL.md y sigue
su proceso. Las referencias están en references/ y el script en scripts/auditar.py.
```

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
| `install.sh` | Instalador para varios agentes |
| `LICENSE`, `NOTICE` | Licencia Apache 2.0 y aviso de autoría |

## Uso

Pídelo con tus palabras («optimiza el SEO de /precios», «¿por qué no salimos en ChatGPT?», «audita el schema del sitio») o invócala por su nombre (`/citable-seo-geo-aeo` en los agentes con comandos de barra).

El script también se usa solo:
```bash
python3 scripts/auditar.py pagina https://ejemplo.com/
python3 scripts/auditar.py pagina ./out/index.html
python3 scripts/auditar.py robots ejemplo.com
python3 scripts/auditar.py pagina https://ejemplo.com/ --json
```

## Actualizar
```bash
git -C ~/.agents/skills/citable-seo-geo-aeo pull
```
Los enlaces apuntan a esa carpeta, así que todos los agentes reciben la actualización.

## Licencia y autoría
Creada por [Sintérgica AI](https://www.sintergica.ai). Se distribuye con la [Licencia Apache 2.0](LICENSE): puedes usarla, modificarla y compartirla gratis, también con fines comerciales, siempre que:

- conserves el archivo [`NOTICE`](NOTICE) y los avisos de autoría en cada copia o versión modificada,
- indiques en los archivos que cambiaste que fueron modificados,
- no uses el nombre ni los logotipos de Sintérgica AI para presentar tu versión como oficial o respaldada por nosotros.

Si la mencionas o la publicas, agradecemos el crédito: «Citable, de Sintérgica AI».
