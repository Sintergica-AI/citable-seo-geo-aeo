#!/usr/bin/env bash
# Copyright 2026 Sintérgica AI
# SPDX-License-Identifier: Apache-2.0
# Instala la skill citable-seo-geo-aeo para todos los agentes compatibles con SKILL.md.
#
#   ./install.sh                 en tu usuario (~/.agents/skills + enlaces)
#   ./install.sh --project [dir] en un proyecto (dir/.agents/skills + enlaces)
#   ./install.sh --all           crea enlaces aunque el agente no esté instalado
#
# La copia canónica vive en .agents/skills/citable-seo-geo-aeo, que leen Codex, Grok y
# otros agentes. Para los que buscan en su propia carpeta se crea un enlace
# simbólico en la carpeta de skills de cada agente instalado (Kaná, Claude
# Code, Gemini CLI, Hermes y sus perfiles, Cursor, OpenCode).
set -euo pipefail

NAME="citable-seo-geo-aeo"
REPO="https://github.com/Sintergica-AI/citable-seo-geo-aeo.git"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"

SCOPE="user"; BASE="$HOME"; ALL=0
while [ $# -gt 0 ]; do
  case "$1" in
    --project) SCOPE="project"; if [ -n "${2:-}" ] && [ "${2#-}" = "$2" ]; then BASE="$2"; shift; else BASE="$PWD"; fi ;;
    --all) ALL=1 ;;
    -h|--help) sed -n '4,13p' "$0"; exit 0 ;;
    *) echo "Opción desconocida: $1" >&2; exit 1 ;;
  esac
  shift
done
BASE="$(cd "$BASE" && pwd -P)"
CANON="$BASE/.agents/skills/$NAME"

# 1. Copia canónica
mkdir -p "$BASE/.agents/skills"
if [ -L "$CANON" ]; then
  echo "· $CANON es un enlace; se deja como está"
elif [ "$(cd "$CANON" 2>/dev/null && pwd -P)" = "$HERE" ]; then
  echo "· La skill ya está en $CANON"
elif [ -d "$CANON/.git" ]; then
  echo "· Actualizando $CANON"; git -C "$CANON" pull --ff-only -q
elif [ -e "$CANON" ]; then
  echo "· Ya existe $CANON (sin git); se reemplaza su contenido"
  rsync -a --delete --exclude .git "$HERE/" "$CANON/"
elif [ "$SCOPE" = "user" ] && command -v git >/dev/null; then
  if [ -d "$HERE/.git" ]; then git clone -q "$HERE" "$CANON" && git -C "$CANON" remote set-url origin "$REPO"
  else git clone -q "$REPO" "$CANON"; fi
  echo "· Instalada en $CANON"
else
  mkdir -p "$CANON"; rsync -a --exclude .git "$HERE/" "$CANON/"
  echo "· Copiada en $CANON"
fi

# 2. Enlaces para los agentes que no leen .agents/skills
link() { # carpeta-del-agente  ruta-relativa-a-la-copia
  local agent_dir="$1" rel="$2" dest="$1/skills/$NAME"
  if [ ! -d "$agent_dir" ] && [ "$ALL" -eq 0 ]; then return; fi
  mkdir -p "$agent_dir/skills"
  if [ -L "$dest" ]; then ln -sfn "$rel" "$dest"; echo "· Enlace actualizado: $dest"
  elif [ -e "$dest" ]; then echo "! $dest ya existe y no es un enlace; bórralo y vuelve a ejecutar para enlazarlo" >&2
  else ln -s "$rel" "$dest"; echo "· Enlace: $dest"; fi
}
for agent in .claude .gemini .hermes .cursor; do
  if [ "$SCOPE" = "project" ] && [ "$agent" = ".hermes" ]; then continue; fi
  link "$BASE/$agent" "../../.agents/skills/$NAME"
done
if [ "$SCOPE" = "user" ]; then
  link "$HOME/.config/opencode" "../../../.agents/skills/$NAME"
  # Perfiles: cada uno tiene su propia carpeta de skills
  for profile in "$HOME"/.hermes/profiles/*/; do
    [ -d "$profile" ] || continue
    ALL_SAVED=$ALL; ALL=1
    link "${profile%/}" "../../../../.agents/skills/$NAME"
    ALL=$ALL_SAVED
  done
fi

# 3. Limpieza del nombre anterior (seo-geo-aeo): solo enlaces, nunca carpetas
for old in "$BASE"/.claude/skills/seo-geo-aeo "$BASE"/.gemini/skills/seo-geo-aeo \
           "$BASE"/.hermes/skills/seo-geo-aeo "$BASE"/.cursor/skills/seo-geo-aeo \
           "$BASE"/.config/opencode/skills/seo-geo-aeo "$BASE"/.hermes/profiles/*/skills/seo-geo-aeo; do
  if [ -L "$old" ]; then rm "$old"; echo "· Enlace anterior retirado: $old"; fi
done
if [ -d "$BASE/.agents/skills/seo-geo-aeo" ]; then
  echo "! Queda la versión anterior en $BASE/.agents/skills/seo-geo-aeo; bórrala cuando quieras" >&2
fi

echo "Listo. Reinicia el agente para que cargue la skill."
