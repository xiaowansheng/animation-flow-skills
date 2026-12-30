#!/usr/bin/env bash
# Install this repository as a standard Agent Skills directory.
#
# Usage:
#   scripts/install.sh [--target agents|claude|opencode|all] [--project]
#                      [--copy] [--force] [--dry-run] [--uninstall]
#
# Default is a user-scope symlink into ~/.agents/skills/<skill-name>.
# The skill name is read from the root SKILL.md frontmatter and must match
# the repository directory name.
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SOURCE="$(cd "$SCRIPT_DIR/.." && pwd)"

TARGET="agents"
SCOPE="user"
MODE="symlink"
FORCE=0
DRY_RUN=0
UNINSTALL=0

usage() {
  sed -n '2,9p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"; shift 2 ;;
    --target=*)
      TARGET="${1#*=}"; shift ;;
    --project)
      SCOPE="project"; shift ;;
    --copy)
      MODE="copy"; shift ;;
    --force)
      FORCE=1; shift ;;
    --dry-run)
      DRY_RUN=1; shift ;;
    --uninstall)
      UNINSTALL=1; shift ;;
    -h|--help)
      usage; exit 0 ;;
    *)
      echo "ERROR: unknown argument: $1" >&2; usage >&2; exit 2 ;;
  esac
done

case "$TARGET" in
  agents|claude|opencode|all) ;;
  *) echo "ERROR: --target must be agents|claude|opencode|all" >&2; exit 2 ;;
esac

# Read skill name from root SKILL.md frontmatter without needing yq.
NAME="$(python3 - "$SOURCE/SKILL.md" <<'PY'
import re, sys, yaml
text = open(sys.argv[1], encoding="utf-8").read()
m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
if not m:
    raise SystemExit("root SKILL.md has no YAML frontmatter")
fm = yaml.safe_load(m.group(1)) or {}
name = fm.get("name")
if not isinstance(name, str) or not name:
    raise SystemExit("root SKILL.md has no name")
print(name)
PY
)"

if [[ -z "$NAME" ]]; then
  echo "ERROR: could not read skill name from $SOURCE/SKILL.md" >&2
  exit 1
fi

if [[ "$UNINSTALL" -eq 0 ]]; then
  if ! python3 "$SOURCE/scripts/validate_skill.py" "$SOURCE" >/dev/null; then
    echo "ERROR: skill validation failed; fix SKILL.md before installing" >&2
    python3 "$SOURCE/scripts/validate_skill.py" "$SOURCE" >&2 || true
    exit 1
  fi
fi

if [[ "$SCOPE" == "project" ]]; then
  BASE_ROOT="$PWD"
  declare -a DESTS
  case "$TARGET" in
    agents)    DESTS=("$BASE_ROOT/.agents/skills/$NAME") ;;
    claude)    DESTS=("$BASE_ROOT/.claude/skills/$NAME") ;;
    opencode)  DESTS=("$BASE_ROOT/.opencode/skills/$NAME") ;;
    all)       DESTS=("$BASE_ROOT/.agents/skills/$NAME" "$BASE_ROOT/.claude/skills/$NAME" "$BASE_ROOT/.opencode/skills/$NAME") ;;
  esac
else
  declare -a DESTS
  case "$TARGET" in
    agents)    DESTS=("$HOME/.agents/skills/$NAME") ;;
    claude)    DESTS=("$HOME/.claude/skills/$NAME") ;;
    opencode)  DESTS=("$HOME/.config/opencode/skills/$NAME") ;;
    all)       DESTS=("$HOME/.agents/skills/$NAME" "$HOME/.claude/skills/$NAME" "$HOME/.config/opencode/skills/$NAME") ;;
  esac
fi

remove_dest() {
  local dest="$1"
  if [[ -L "$dest" ]]; then
    rm -f "$dest"
  elif [[ -d "$dest" ]]; then
    rm -rf "$dest"
  elif [[ -e "$dest" ]]; then
    rm -f "$dest"
  fi
}

for dest in "${DESTS[@]}"; do
  if [[ "$UNINSTALL" -eq 1 ]]; then
    if [[ -e "$dest" || -L "$dest" ]]; then
      if [[ "$DRY_RUN" -eq 1 ]]; then
        echo "[dry-run] remove $dest"
      else
        remove_dest "$dest"
        echo "Removed $dest"
      fi
    else
      echo "Not installed: $dest"
    fi
    continue
  fi

  if [[ -e "$dest" || -L "$dest" ]]; then
    if [[ -L "$dest" && "$(readlink -f "$dest")" == "$SOURCE" ]]; then
      echo "Already installed: $dest -> $SOURCE"
      continue
    fi
    if [[ "$FORCE" -ne 1 ]]; then
      echo "ERROR: destination exists: $dest (use --force to replace)" >&2
      exit 1
    fi
  fi

  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] install $NAME ($MODE) -> $dest from $SOURCE"
    continue
  fi

  mkdir -p "$(dirname "$dest")"
  if [[ -e "$dest" || -L "$dest" ]]; then
    remove_dest "$dest"
  fi

  if [[ "$MODE" == "symlink" ]]; then
    ln -s "$SOURCE" "$dest"
    echo "Installed symlink: $dest -> $SOURCE"
  else
    tmp="$(mktemp -d "${TMPDIR:-/tmp}/animflow-install.XXXXXX")"
    tar -C "$SOURCE" \
      --exclude=.git --exclude=.pytest_cache --exclude=__pycache__ --exclude='*.pyc' \
      -cf - . | tar -C "$tmp" -xf -
    mv "$tmp" "$dest"
    echo "Installed copy: $dest"
  fi
done

if [[ "$UNINSTALL" -eq 0 && "$DRY_RUN" -eq 0 ]]; then
  echo
  echo "Installed standard skill '$NAME'. Verify with:"
  echo "  python3 \"$SOURCE/scripts/validate_skill.py\" \"$SOURCE\""
fi
