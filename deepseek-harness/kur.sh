#!/usr/bin/env bash
# Installs the IPRwise MCP server, 8 IPRwise skills, and verification rules into DeepSeek Harness (~/.dsh).
# Safe to re-run: a file is written only when its content changes, after a .bak-<time> copy is made next to it.
# Usage: bash deepseek-harness/kur.sh [profile]
set -euo pipefail

PROFILE="${1:-desktop}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
DSH="${DSH_HOME:-$HOME/.dsh}"
STAMP="$(date +%Y%m%d-%H%M%S)"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required. Install it, then re-run." >&2
  exit 1
fi

PATCH_FILE="$DSH/profiles/$PROFILE/cordis.patch.yml"
if [[ ! -f "$PATCH_FILE" ]]; then
  echo "Not found: $PATCH_FILE. Open and close DeepSeek Harness once, then re-run." >&2
  exit 1
fi

python3 - "$PATCH_FILE" "$HERE/cordis.patch.yml" "$STAMP" <<'PY'
import re, shutil, sys
patch_path, frag_path, stamp = sys.argv[1:4]
with open(patch_path, encoding='utf-8', newline='') as f:
    raw = f.read()
with open(frag_path, encoding='utf-8') as f:
    frag = f.read().strip() + '\n'
text = raw.replace('\r\n', '\n')
pattern = r'(?m)^(?:#[^\n]*(?:iprwise|IPRWISE)[^\n]*\n)*- (?:insert:\n[ \t]+- )?id: mcp-iprwise[ \t]*\n(?:[ \t]+[^\n]*(?:\n|$))*'
body = re.sub(pattern, '', text).rstrip('\n')
new_text = (body + '\n' if body else '') + frag
if new_text == text:
    print('MCP patch is already up to date; not changed.')
else:
    backup = f'{patch_path}.bak-{stamp}'
    shutil.copy2(patch_path, backup)
    with open(patch_path, 'w', encoding='utf-8', newline='') as f:
        f.write(new_text.replace('\n', '\r\n') if '\r\n' in raw else new_text)
    print(f'Updated MCP patch: {patch_path} (backup: {backup})')
PY

mkdir -p "$DSH/skills"
count=0
for pair in "filing-strategy:iprwise-filing-strategy" "pre-filing-check:iprwise-pre-filing-check" "foreign-associate:iprwise-foreign-associate" "refusal-triage:iprwise-refusal-triage" "ip-watch-and-leads:iprwise-watch-and-leads" "invoice-audit:iprwise-invoice-audit" "patent-dossier:iprwise-patent-dossier" "get-started:iprwise-get-started"; do
  src="${pair%%:*}"
  dst="${pair##*:}"
  if [[ ! -d "$REPO/skills/$src" ]]; then
    echo "Missing folder: $REPO/skills/$src. Download the repository again." >&2
    exit 1
  fi
  rm -rf "${DSH:?}/skills/$dst"
  cp -R "$REPO/skills/$src" "$DSH/skills/$dst"
  count=$((count + 1))
done
echo "Copied $count IPRwise skills to $DSH/skills"

python3 - "$DSH/AGENTS.md" "$HERE/AGENTS.md" "$STAMP" <<'PY'
import os, shutil, sys
agents_path, rules_path, stamp = sys.argv[1:4]
start, end = '<!-- iprwise:baslangic -->', '<!-- iprwise:bitis -->'
with open(rules_path, encoding='utf-8') as f:
    block = f'{start}\n{f.read().rstrip()}\n{end}\n'
raw = None
if os.path.exists(agents_path):
    with open(agents_path, encoding='utf-8', newline='') as f:
        raw = f.read()
old = (raw or '').replace('\r\n', '\n')
i, j = old.find(start), old.find(end)
if i >= 0 and j > i:
    out = old[:i] + block + old[j + len(end):].lstrip('\n')
elif old.strip():
    out = old.rstrip() + '\n\n' + block
else:
    out = block
if out == old:
    print('Rules are already up to date; not changed.')
else:
    if raw is not None:
        shutil.copy2(agents_path, f'{agents_path}.bak-{stamp}')
    with open(agents_path, 'w', encoding='utf-8', newline='') as f:
        f.write(out.replace('\n', '\r\n') if raw and '\r\n' in raw else out)
    print(f'Updated rules in {agents_path}')
PY

if [[ -z "${IPRWISE_API_KEY:-}" ]]; then
  echo "Next: generate a free Personal MCP API Key (iprw_key_...) at https://www.iprwise.com/ai and export IPRWISE_API_KEY in your shell profile."
fi
echo "Done. Quit DeepSeek Harness completely and reopen; tools appear under mcp__iprwise__*."
