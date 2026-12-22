#!/usr/bin/env bash
# Installs the IPRwise MCP server, 6 IP workflow skills, and verification rules into DeepSeek Harness (~/.dsh).
# Usage: bash deepseek-harness/kur.sh [profile]
set -euo pipefail

PROFILE="${1:-desktop}"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/.." && pwd)"
DSH="${DSH_HOME:-$HOME/.dsh}"
STAMP="$(date +%Y%m%d-%H%M%S)"

PATCH_FILE="$DSH/profiles/$PROFILE/cordis.patch.yml"
if [[ ! -f "$PATCH_FILE" ]]; then
  echo "Not found: $PATCH_FILE. Open and close DeepSeek Harness once, then re-run." >&2
  exit 1
fi

cp "$PATCH_FILE" "$PATCH_FILE.bak-$STAMP"
python3 - "$PATCH_FILE" "$HERE/cordis.patch.yml" <<'PY'
import re, sys
patch_path, frag_path = sys.argv[1], sys.argv[2]
text = open(patch_path, encoding='utf-8').read().replace('\r\n', '\n')
frag = open(frag_path, encoding='utf-8').read().replace('\r\n', '\n').strip() + '\n'
pattern = r'(?m)^(?:#[^\n]*(?:iprwise|IPRWISE)[^\n]*\n)*- (?:insert:\n[ \t]+- )?id: mcp-iprwise[ \t]*\n(?:[ \t]+[^\n]*(?:\n|$))*'
body = re.sub(pattern, '', text).rstrip('\n')
new_text = (body + '\n' if body else '') + frag
open(patch_path, 'w', encoding='utf-8', newline='\n').write(new_text)
PY
echo "Updated MCP patch: $PATCH_FILE"

mkdir -p "$DSH/skills"
for pair in "filing-strategy:iprwise-filing-strategy" "pre-filing-check:iprwise-pre-filing-check" "foreign-associate:iprwise-foreign-associate" "refusal-triage:iprwise-refusal-triage" "ip-watch-and-leads:iprwise-watch-and-leads" "get-started:iprwise-get-started"; do
  src="${pair%%:*}"
  dst="${pair##*:}"
  if [[ -d "$REPO/skills/$src" ]]; then
    rm -rf "$DSH/skills/$dst"
    cp -R "$REPO/skills/$src" "$DSH/skills/$dst"
  fi
done
echo "Copied 6 IPRwise skills to $DSH/skills"

AGENTS_FILE="$DSH/AGENTS.md"
if [[ -f "$AGENTS_FILE" ]]; then
  cp "$AGENTS_FILE" "$AGENTS_FILE.bak-$STAMP"
fi
python3 - "$AGENTS_FILE" "$HERE/AGENTS.md" <<'PY'
import os, sys
agents_path, rules_path = sys.argv[1], sys.argv[2]
start, end = '<!-- iprwise:baslangic -->', '<!-- iprwise:bitis -->'
block = f"{start}\n{open(rules_path, encoding='utf-8').read().strip()}\n{end}\n"
if os.path.exists(agents_path):
    old = open(agents_path, encoding='utf-8').read()
    i, j = old.find(start), old.find(end)
    if i >= 0 and j > i:
        rest = old[j + len(end):].lstrip('\r\n')
        out = old[:i] + block + rest
    else:
        out = old.rstrip() + '\n\n' + block
else:
    out = block
open(agents_path, 'w', encoding='utf-8', newline='\n').write(out)
PY
echo "Updated rules in $AGENTS_FILE"

if [[ -z "${IPRWISE_API_KEY:-}" ]]; then
  echo "Next: generate a free Personal MCP API Key (iprw_key_...) at https://www.iprwise.com/ai and export IPRWISE_API_KEY in your shell profile."
fi
echo "Done. Quit DeepSeek Harness completely and reopen; tools appear under mcp__iprwise__*."
