#!/usr/bin/env python3
# Copyright 2026 Sintérgica AI
# SPDX-License-Identifier: Apache-2.0
"""Auditoría rápida SEO / AEO / GEO. Solo biblioteca estándar.

Uso:
  python3 auditar.py pagina <url | archivo.html> [--json]
  python3 auditar.py robots <dominio | url>   [--json]
"""
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = "Mozilla/5.0 (compatible; auditoria-seo-geo-aeo/1.0)"

AI_BOTS = {
    "OAI-SearchBot": "búsqueda ChatGPT",
    "ChatGPT-User": "visitas de usuario ChatGPT",
    "GPTBot": "entrenamiento OpenAI",
    "Claude-SearchBot": "búsqueda Claude",
    "Claude-User": "visitas de usuario Claude",
    "ClaudeBot": "entrenamiento Anthropic",
    "PerplexityBot": "índice Perplexity",
    "Perplexity-User": "visitas de usuario Perplexity",
    "Google-Extended": "Gemini / entrenamiento Google",
    "Applebot-Extended": "modelos Apple",
    "Bingbot": "Bing y Copilot",
    "Googlebot": "Google (incluye AI Overviews)",
    "CCBot": "Common Crawl",
}


def fetch(target):
    if re.match(r"^https?://", target):
        req = urllib.request.Request(target, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read().decode(r.headers.get_content_charset() or "utf-8", "replace")
                return r.status, dict(r.headers), body, r.geturl()
        except urllib.error.HTTPError as e:
            return e.code, dict(e.headers), e.read().decode("utf-8", "replace"), target
    with open(target, encoding="utf-8") as f:
        return None, {}, f.read(), target


class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self.in_title = "", False
        self.lang = None
        self.meta, self.links = {}, []
        self.headings, self.cur_h = [], None
        self.jsonld, self.in_jsonld, self.buf = [], False, ""
        self.imgs = []
        self.anchors = []
        self.text, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self.in_title = True
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or a.get("http-equiv") or "").lower()
            if key:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            self.links.append(a)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.cur_h = [tag, ""]
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.in_jsonld, self.buf = True, ""
        elif tag in ("script", "style", "noscript", "template"):
            self.skip += 1
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "a":
            self.anchors.append(a.get("href", ""))

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif self.cur_h and tag == self.cur_h[0]:
            self.headings.append((tag, " ".join(self.cur_h[1].split())))
            self.cur_h = None
        elif tag == "script" and self.in_jsonld:
            self.jsonld.append(self.buf)
            self.in_jsonld = False
        elif tag in ("script", "style", "noscript", "template") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if self.in_jsonld:
            self.buf += data
            return
        if self.cur_h:
            self.cur_h[1] += data
        if not self.skip:
            self.text.append(data)


def jsonld_types(blocks):
    types, errors = [], []

    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if t:
                types.extend(t if isinstance(t, list) else [t])
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)

    for i, b in enumerate(blocks):
        try:
            walk(json.loads(b))
        except json.JSONDecodeError as e:
            errors.append(f"bloque {i + 1}: {e}")
    return types, errors


def audit_page(target):
    status, headers, html, final = fetch(target)
    p = Parser()
    p.feed(html)
    title = " ".join(p.title.split())
    desc = p.meta.get("description", "")
    robots = p.meta.get("robots", "") + " " + headers.get("X-Robots-Tag", headers.get("x-robots-tag", ""))
    canon = [l.get("href") for l in p.links if "canonical" in l.get("rel", "").lower()]
    hreflang = {l.get("hreflang"): l.get("href") for l in p.links if l.get("hreflang")}
    h1 = [h for t, h in p.headings if t == "h1"]
    types, ld_err = jsonld_types(p.jsonld)
    words = len(re.findall(r"\w+", " ".join(p.text)))
    no_alt = [i.get("src", "")[:80] for i in p.imgs if "alt" not in i]
    no_size = [i.get("src", "")[:80] for i in p.imgs if not (i.get("width") and i.get("height"))]
    questions = [h for t, h in p.headings if t in ("h2", "h3") and (h.endswith("?") or h.startswith("¿"))]
    levels = [int(t[1]) for t, _ in p.headings]
    jumps = [f"h{a}→h{b}" for a, b in zip(levels, levels[1:]) if b - a > 1]
    og = {k: v for k, v in p.meta.items() if k.startswith("og:") or k.startswith("twitter:")}

    issues = []
    if status and status != 200:
        issues.append(("CRÍTICO", f"Código HTTP {status}"))
    if "noindex" in robots.lower():
        issues.append(("CRÍTICO", f"noindex presente: {robots.strip()}"))
    if not title:
        issues.append(("CRÍTICO", "Sin <title>"))
    elif not 30 <= len(title) <= 65:
        issues.append(("IMPORTANTE", f"Título de {len(title)} caracteres (ideal 50-60)"))
    if not desc:
        issues.append(("IMPORTANTE", "Sin metadescripción"))
    elif not 110 <= len(desc) <= 165:
        issues.append(("IMPORTANTE", f"Metadescripción de {len(desc)} caracteres (ideal 120-160)"))
    if len(h1) != 1:
        issues.append(("IMPORTANTE", f"{len(h1)} H1 (debe haber uno)"))
    if not canon:
        issues.append(("IMPORTANTE", "Sin canonical"))
    elif len(canon) > 1:
        issues.append(("CRÍTICO", f"{len(canon)} canonical distintos"))
    if not p.lang:
        issues.append(("IMPORTANTE", "Sin atributo lang en <html>"))
    if hreflang and "x-default" not in hreflang:
        issues.append(("OPORTUNIDAD", "hreflang sin x-default"))
    if ld_err:
        issues.append(("CRÍTICO", "JSON-LD inválido: " + "; ".join(ld_err)))
    if not types:
        issues.append(("IMPORTANTE", "Sin datos estructurados JSON-LD"))
    if words < 150:
        issues.append(("CRÍTICO", f"Solo {words} palabras en el HTML del servidor: ¿contenido renderizado solo en cliente?"))
    if no_alt:
        issues.append(("IMPORTANTE", f"{len(no_alt)} imágenes sin atributo alt"))
    if no_size:
        issues.append(("OPORTUNIDAD", f"{len(no_size)} imágenes sin width/height (riesgo de CLS)"))
    if jumps:
        issues.append(("OPORTUNIDAD", "Saltos en encabezados: " + ", ".join(sorted(set(jumps)))))
    if not questions:
        issues.append(("OPORTUNIDAD", "Ningún H2/H3 en forma de pregunta (AEO)"))
    if questions and "FAQPage" not in types:
        issues.append(("OPORTUNIDAD", "Hay preguntas en encabezados pero no FAQPage"))
    if "og:image" not in og:
        issues.append(("IMPORTANTE", "Sin og:image"))
    if "viewport" not in p.meta:
        issues.append(("IMPORTANTE", "Sin meta viewport"))

    return {
        "url": final, "status": status, "lang": p.lang,
        "title": title, "title_len": len(title),
        "description": desc, "description_len": len(desc),
        "robots": robots.strip(), "canonical": canon, "hreflang": hreflang,
        "h1": h1, "headings": p.headings[:40], "question_headings": questions,
        "jsonld_types": sorted(set(types)), "words_in_html": words,
        "images": len(p.imgs), "images_without_alt": no_alt[:10],
        "internal_links": sum(1 for h in p.anchors if h.startswith("/") or urllib.parse.urlparse(h).netloc in final),
        "open_graph": og, "issues": issues,
    }


def parse_robots(txt):
    groups, agents, rules, last_was_rule = {}, [], [], False
    sitemaps = []
    for raw in txt.splitlines():
        line = raw.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        k, v = [s.strip() for s in line.split(":", 1)]
        k = k.lower()
        if k == "user-agent":
            if last_was_rule:
                for a in agents:
                    groups.setdefault(a.lower(), []).extend(rules)
                agents, rules = [], []
            agents.append(v)
            last_was_rule = False
        elif k in ("allow", "disallow"):
            rules.append((k, v))
            last_was_rule = True
        elif k == "sitemap":
            sitemaps.append(v)
    for a in agents:
        groups.setdefault(a.lower(), []).extend(rules)
    return groups, sitemaps


def root_status(rules):
    """Estado de la raíz '/' según la regla más específica."""
    best = ("allow", "")
    for k, v in rules:
        if v and "/".startswith(v.rstrip("$")) and len(v) >= len(best[1]):
            best = (k, v)
        elif k == "disallow" and v == "/":
            best = (k, v)
    return "permitido" if best[0] == "allow" or best[1] == "" else "BLOQUEADO"


def audit_robots(target):
    if not target.startswith("http"):
        target = "https://" + target
    u = urllib.parse.urlparse(target)
    base = f"{u.scheme}://{u.netloc}"
    status, _, txt, _ = fetch(base + "/robots.txt")
    groups, sitemaps = parse_robots(txt if status == 200 else "")
    out = {"robots_status": status, "sitemaps": sitemaps, "bots": {}}
    for bot, use in AI_BOTS.items():
        rules = groups.get(bot.lower())
        source = bot
        if rules is None:
            rules, source = groups.get("*", []), "*"
        out["bots"][bot] = {"uso": use, "raiz": root_status(rules), "grupo": source}
    lstatus, _, ltxt, _ = fetch(base + "/llms.txt")
    out["llms_txt"] = {"status": lstatus, "bytes": len(ltxt) if lstatus == 200 else 0,
                       "empieza_con_h1": lstatus == 200 and ltxt.lstrip().startswith("# ")}
    issues = []
    if status != 200:
        issues.append(("IMPORTANTE", f"robots.txt responde {status}"))
    if not sitemaps:
        issues.append(("IMPORTANTE", "robots.txt sin línea Sitemap:"))
    for bot in ("OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Googlebot", "Bingbot"):
        if out["bots"][bot]["raiz"] == "BLOQUEADO":
            issues.append(("CRÍTICO", f"{bot} bloqueado: no aparecerás en {AI_BOTS[bot]}"))
    if lstatus != 200:
        issues.append(("OPORTUNIDAD", "Sin /llms.txt"))
    out["issues"] = issues
    return out


def print_report(data):
    for k, v in data.items():
        if k == "issues":
            continue
        if k == "headings":
            print("headings:")
            for t, h in v:
                print(f"  {t}: {h[:100]}")
        elif k == "bots":
            print("bots:")
            for b, d in v.items():
                print(f"  {b:<18} {d['raiz']:<10} (grupo {d['grupo']}) · {d['uso']}")
        else:
            print(f"{k}: {v}")
    print("\nHALLAZGOS")
    if not data["issues"]:
        print("  Sin hallazgos automáticos. Revisa a mano los checklists.")
    order = {"CRÍTICO": 0, "IMPORTANTE": 1, "OPORTUNIDAD": 2}
    for level, msg in sorted(data["issues"], key=lambda x: order[x[0]]):
        print(f"  [{level}] {msg}")


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("pagina", "robots"):
        print(__doc__)
        sys.exit(1)
    data = audit_page(sys.argv[2]) if sys.argv[1] == "pagina" else audit_robots(sys.argv[2])
    if "--json" in sys.argv:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print_report(data)


if __name__ == "__main__":
    main()
