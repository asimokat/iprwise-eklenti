"""Consistency checks for this repository. Standard library only, no network, no AI model.

Usage: python .github/scripts/validate_manifests.py [--openapi FILE_OR_URL]
With --openapi it only compares lobe-plugin.json with that OpenAPI document.
"""
import glob
import json
import os
import re
import subprocess
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
TOOLS = 36
MCP_URL = 'https://www.iprwise.com/mcp'
VERSIONED = ['plugin.json', '.antigravity-plugin/plugin.json', '.codex-plugin/plugin.json',
             '.cursor-plugin/plugin.json', 'gemini-extension.json', 'kimi.plugin.json']
TRANSLATIONS = ['README.zh-CN.md', 'docs/README.ja.md', 'docs/README.ko.md']
LOCALES = ['en', 'tr', 'zh', 'ja', 'ko']
WORDS = 'zero one two three four five six seven eight nine ten eleven twelve'.split()
# Limits of the OpenAI plugin directory (developers.openai.com/plugins/deploy/submission-errors).
OPENAI_LIMITS = {'displayName': 30, 'shortDescription': 30, 'longDescription': 4000}
err = []


def read(path):
    with open(path, encoding='utf-8-sig') as f:
        return f.read()


def load(path):
    try:
        return json.loads(read(path))
    except (OSError, ValueError) as e:
        err.append(f'{path}: {e}')
        return {}


def check(ok, message):
    if not ok:
        err.append(message)


def named(name, text):
    return re.search(r'(?<![A-Za-z0-9_-])' + re.escape(name) + r'(?![A-Za-z0-9_-])', text)


def split_front(path):
    m = re.match(r'---\n(.*?)\n---\n(.*)', read(path), flags=re.S)
    if not m:
        err.append(f'{path}: no frontmatter')
        return {}, ''
    fields = dict(l.split(':', 1) for l in m.group(1).splitlines() if re.match(r'\w+:', l))
    return {k: v.strip() for k, v in fields.items()}, m.group(2)


def compare_lobe(source):
    if re.match(r'https?://', source):
        req = urllib.request.Request(source, headers={'User-Agent': 'plugin-manifest-check'})
        with urllib.request.urlopen(req, timeout=30) as r:
            doc = json.load(r)
    else:
        doc = load(source)
    base = doc['servers'][0]['url'].rstrip('/')
    ops = {o['get']['operationId']: (base + p, o['get'].get('parameters', []))
           for p, o in doc['paths'].items() if 'get' in o and not o['get'].get('security')}
    funcs = {a['name']: a for a in load('lobe-plugin.json')['api']}
    check(not set(ops) - set(funcs), f'lobe-plugin.json misses {sorted(set(ops) - set(funcs))}')
    check(not set(funcs) - set(ops), f'lobe-plugin.json has unknown functions {sorted(set(funcs) - set(ops))}')
    for name in sorted(set(ops) & set(funcs)):
        url, params = ops[name]
        schema = funcs[name]['parameters']
        want = {p['name']: p['schema'] for p in params}
        have = schema['properties']
        check(funcs[name]['url'] == url, f'{name}: address differs')
        check(set(want) == set(have), f'{name}: parameters differ: {sorted(set(want) ^ set(have))}')
        required = {p['name'] for p in params if p.get('required')}
        check(required == set(schema.get('required', [])), f'{name}: required parameters differ')
        for p in set(want) & set(have):
            check(want[p]['type'] == have[p]['type'], f'{name}.{p}: type differs')
            check(set(have[p].get('enum', [])) <= set(want[p].get('enum', have[p].get('enum', []))),
                  f'{name}.{p}: value not in the OpenAPI list')
    return f'{len(funcs)} functions match {len(ops)} keyless operations'


def check_repository():
    tracked = subprocess.run(['git', 'ls-files', '-co', '--exclude-standard'], capture_output=True,
                             text=True, encoding='utf-8', check=True).stdout.splitlines()
    data = {f: load(f) for f in tracked if f.endswith('.json')}
    texts = {f: read(f) for f in tracked if not f.endswith('.png') and os.path.isfile(f)}

    # versions
    versions = {f: data[f].get('version') for f in VERSIONED}
    version = versions['plugin.json']
    check(len(set(versions.values())) == 1, f'versions differ: {versions}')
    top = re.search(r'^## (\d+\.\d+\.\d+)', texts['CHANGELOG.md'], flags=re.M)
    check(top and top.group(1) == version, 'the first CHANGELOG.md entry is not the manifest version')

    # MCP address in every manifest that carries one
    for f, path in (('.mcp.json', ('mcpServers', 'iprwise', 'url')), ('mcp.json', ('mcpServers', 'iprwise', 'url')),
                    ('mcp_config.json', ('mcpServers', 'iprwise', 'serverUrl')),
                    ('gemini-extension.json', ('mcpServers', 'iprwise', 'httpUrl')),
                    ('kimi.plugin.json', ('mcpServers', 'iprwise', 'url'))):
        value = data[f]
        for key in path:
            value = value.get(key, {}) if isinstance(value, dict) else {}
        check(value == MCP_URL, f'{f}: MCP address must be {MCP_URL}')
    check(f'url: {MCP_URL}\n' in texts['smithery.yaml'], f'smithery.yaml: MCP address must be {MCP_URL}')

    # text rules for every file
    for f, text in texts.items():
        for i, line in enumerate(text.split('\n'), 1):
            check(not re.search(r'https://iprwise\.com', line), f'{f}:{i}: address without www.')
            check(not re.search(r'iprw_key_[A-Za-z0-9]{10,}', line), f'{f}:{i}: looks like a real key')
            check('\u2014' not in line, f'{f}:{i}: em dash')
    with open('deepseek-harness/kur.sh', 'rb') as f:
        check(b'\r' not in f.read(), 'deepseek-harness/kur.sh must have LF line endings')

    # tools
    readme = texts['README.md']
    rules = texts['rules/AGENTS.md']
    tools = re.findall(r'^\| `([a-z0-9_]+)` \|.*\| yes \|$', readme, flags=re.M)
    check(len(tools) == len(set(tools)) == TOOLS, f'README.md lists {len(set(tools))} tools, expected {TOOLS}')
    for f in ['rules/AGENTS.md'] + TRANSLATIONS:
        missing = [t for t in tools if not named(t, texts[f])]
        check(not missing, f'{f}: tools missing: {", ".join(missing)}')
    count_re = re.compile(r'(\d+)[ -](?:strictly )?(?:read-only|salt okunur)|(\d+) ?(?:種の読み取り専用|개 읽기 전용|个只读)|(\d+)-tool ')
    for f, text in texts.items():
        if f == 'CHANGELOG.md':
            continue
        for m in count_re.finditer(text):
            n = next(g for g in m.groups() if g)
            check(int(n) == TOOLS, f'{f}: says {n} tools, expected {TOOLS}')
    groups = [int(n) for n in re.findall(r'^\*\*[^\n]*\((\d+)\)\*\*', readme, flags=re.M)]
    check(sum(groups) == TOOLS, f'README.md tool groups add up to {sum(groups)}')
    for f in TRANSLATIONS:
        got = [int(n) for n in re.findall(r'^\d\. \*\*[^\n]*[（(](\d+)[^\n]*?[）)]：?:?\*\*', texts[f], flags=re.M)]
        check(got == groups, f'{f}: tool groups {got}, README.md has {groups}')

    # skills
    skills = sorted(os.path.basename(os.path.dirname(p)) for p in glob.glob('skills/*/SKILL.md'))
    agents = sorted(os.path.basename(p)[:-3] for p in glob.glob('agents/*.md'))
    n, a = len(skills), len(agents)
    body = ''
    for s in skills:
        fields, steps = split_front(f'skills/{s}/SKILL.md')
        body += steps
        check(fields.get('name') == s, f'skills/{s}: name must be {s}')
        text = fields.get('description', '')
        check(0 < len(text.strip('"')) <= 1024, f'skills/{s}: description missing or longer than 1024 characters')
        check(text.startswith('"') == text.endswith('"') and (text.startswith('"') or ': ' not in text),
              f'skills/{s}: a description with a colon must be quoted')
    uncovered = [t for t in tools if not named(t, body)]
    check(not uncovered, 'tools named by no skill: ' + ', '.join(uncovered))
    listed = ['README.md', 'rules/AGENTS.md', 'llms-install.md', 'deepseek-harness/kur.sh',
              'deepseek-harness/kur.ps1', 'skills/get-started/SKILL.md'] + TRANSLATIONS
    for f in listed:
        missing = [s for s in skills if not named(s, texts[f])]
        check(not missing, f'{f}: skills missing: {", ".join(missing)}')
    phrases = {
        'plugin.json': [f'{WORDS[n].capitalize()} skills ({WORDS[n - 1]} workflows'],
        '.codex-plugin/plugin.json': [f'{WORDS[n].capitalize()} skills ({WORDS[n - 1]} workflows'],
        'README.md': [f'**{n} skills**', f'**{a} agents**', f'**{n} skill**', f'**{a} alt ajan**'],
        'README.zh-CN.md': [f'**{n} 项', f'**{a} 个智能体**', f'{n} 项技能与 {a} 个智能体'],
        'docs/README.ja.md': [f'**{n}種の', f'**{a}種のエージェント**', f'{n}種のスキルと{a}種のエージェント'],
        'docs/README.ko.md': [f'**{n}개', f'**{a}개 에이전트**', f'{n}개 스킬과 {a}개 에이전트'],
        'kimi.plugin.json': [f'{n} IP skills + {a} agents'],
        '.kimi-plugin/locales/en.json': [f'{n} IP skills + {a} agents'],
        '.kimi-plugin/locales/tr.json': [f"{n} fikri mülkiyet skill'i + {a} alt ajan"],
        '.kimi-plugin/locales/zh.json': [f'{n} 项技能 + {a} 个智能体'],
        '.kimi-plugin/locales/ja.json': [f'{n}種の専門スキル＋{a}種のエージェント'],
        '.kimi-plugin/locales/ko.json': [f'{n}개 실무 스킬 + {a}개 에이전트'],
        'llms-install.md': [f'{WORDS[n]} skills'],
        'deepseek-harness/kur.sh': [f', {n} IPRwise skills'],
        'deepseek-harness/kur.ps1': [f') {n} IPRwise skill'],
    }
    for f, wanted in phrases.items():
        for p in wanted:
            check(p in texts[f], f'{f} does not say "{p}"')

    # agents: the Kimi copies differ only in the frontmatter
    check(agents == sorted(os.path.basename(p)[:-3] for p in glob.glob('.kimi-plugin/agents/*.md')),
          '.kimi-plugin/agents and agents hold different files')
    for name in agents:
        main, main_body = split_front(f'agents/{name}.md')
        kimi, kimi_body = split_front(f'.kimi-plugin/agents/{name}.md')
        check(main.get('name') == kimi.get('name') == name, f'agent {name}: name must be {name}')
        check(main.get('description') == kimi.get('description') and re.fullmatch(r'"[^"]{1,1024}"', main.get('description', '')),
              f'agent {name}: descriptions must be equal, quoted and at most 1024 characters')
        check(main_body == kimi_body, f'agent {name}: the two copies have different text')
        check(main.get('subagent') == main.get('inheritMcp') == 'true', f'agent {name}: subagent and inheritMcp must be true')
        check('tools' not in kimi, f'agent {name}: a tools list in the Kimi copy hides the IPRwise tools')
        for f in ['README.md', 'skills/get-started/SKILL.md'] + TRANSLATIONS:
            check(named(name, texts[f]), f'{f}: agent {name} missing')
        for s in re.findall(r'`([a-z]+(?:-[a-z]+)+)`', main_body):
            check(s in skills, f'agent {name}: unknown skill {s}')

    # the three rule files
    mdc = texts['rules/iprwise.mdc'].split('\n')
    check(mdc[0] == mdc[3] == '---' and mdc[4] == '' and '\n'.join(mdc[5:]) == rules, 'rules/iprwise.mdc differs from rules/AGENTS.md')
    deep = texts['deepseek-harness/AGENTS.md'].split('\n')
    size = rules.count('\n')
    check('\n'.join(deep[:size]) + '\n' == rules and len(deep) == size + 6, 'deepseek-harness/AGENTS.md differs from rules/AGENTS.md')

    # descriptions and store limits
    ag = data['.antigravity-plugin/plugin.json']
    check(120 <= len(ag.get('description', '')) <= 160, f'Antigravity description has {len(ag.get("description", ""))} characters, allowed 120 to 160')
    known = {'$schema', 'name', 'displayName', 'version', 'description', 'logo', 'suggestedPrompts', 'author', 'homepage', 'repository', 'license', 'keywords'}
    check(set(ag) <= known, f'Antigravity manifest has unknown fields {sorted(set(ag) - known)}')
    same = [data[f].get('description') for f in VERSIONED if f != '.antigravity-plugin/plugin.json']
    check(len(set(same)) == 1, 'the long descriptions of the five manifests differ')
    words = [tuple(data[f].get('keywords', [])) for f in VERSIONED if f != 'gemini-extension.json']
    check(len(set(words)) == 1, 'keywords differ between manifests')
    openai = data['plugin.json'].get('extensions', {}).get('com.openai', {})
    root_ui, codex_ui = openai.get('interface', {}), data['.codex-plugin/plugin.json'].get('interface', {})
    for field, limit in OPENAI_LIMITS.items():
        check(0 < len(root_ui.get(field, '')) <= limit, f'plugin.json {field}: {len(root_ui.get(field, ""))} characters, allowed {limit}')
    check(all(len(p) <= 128 for p in root_ui.get('defaultPrompt', [])), 'plugin.json: a default prompt is longer than 128 characters')
    # The OpenAI portal sets developerName from the verified identity; the website address differs on purpose.
    for field in set(root_ui) - {'developerName', 'websiteURL'}:
        check(root_ui[field] == codex_ui.get(field), f'{field} differs between plugin.json and .codex-plugin/plugin.json')

    # Kimi locales
    kimi_ui = data['kimi.plugin.json'].get('interface', {})
    locales = {l: data.get(f'.kimi-plugin/locales/{l}.json', {}) for l in LOCALES}
    for l, d in locales.items():
        check(set(d) == set(locales['en']), f'locale {l}: fields differ from en')
        for number in ('36', '191', '12', '13'):
            check(number in d.get('longDescription', ''), f'locale {l}: {number} missing')
        for name in ('PTO/SB/08', 'LEDES 1998B', 'INPADOC', 'MGS', 'TSDR'):
            check(name in d.get('longDescription', ''), f'locale {l}: {name} missing')
    for field, value in locales['en'].items():
        check(kimi_ui.get(field) == value, f'kimi.plugin.json {field} differs from the en locale')

    # paths named in the manifests
    def path_exists(f, value):
        for p in value if isinstance(value, list) else [value]:
            check(isinstance(p, str) and os.path.exists(p), f'{f}: path {p} does not exist')
    cursor, kimi, codex = data['.cursor-plugin/plugin.json'], data['kimi.plugin.json'], data['.codex-plugin/plugin.json']
    for f, values in (
            ('plugin.json', [openai.get('onboardingSkill')] + [root_ui.get(k) for k in ('composerIcon', 'composerIconDark', 'logo', 'logoDark')]),
            ('.codex-plugin/plugin.json', [codex.get('skills'), codex.get('mcpServers')] + [codex_ui.get(k) for k in ('composerIcon', 'composerIconDark', 'logo', 'logoDark')]),
            ('.cursor-plugin/plugin.json', [cursor.get(k) for k in ('logo', 'rules', 'skills', 'agents', 'mcpServers')]),
            ('.antigravity-plugin/plugin.json', [ag.get('logo')]),
            ('gemini-extension.json', [data['gemini-extension.json'].get('contextFileName')]),
            ('kimi.plugin.json', [kimi.get('skills'), kimi.get('agents'), kimi.get('systemPromptPath'), kimi_ui.get('locales')])):
        for v in values:
            path_exists(f, v)
    for f in ['README.md'] + TRANSLATIONS:
        for target in re.findall(r'\]\((?!https?://|#)([^)#]+)', texts[f]):
            path_exists(f, os.path.normpath(os.path.join(os.path.dirname(f), target)))
    first = readme.split('## Setup across AI clients')[0]
    for p in ['lobe-plugin.json', '.cursor-plugin/plugin.json', '.codex-plugin/plugin.json', '.agents/plugins/marketplace.json',
              'smithery.yaml', 'rules/iprwise.mdc', '.github/workflows/', '.mcp.json']:
        check(f'`{p}`' in first, f'README.md: {p} not in the file table')
    lobe = data['lobe-plugin.json'].get('api', [])
    check(f'with {len(lobe)} REST functions' in readme, f'README.md does not say "with {len(lobe)} REST functions"')
    return f'version {version}, {len(set(tools))} tools, {n} skills, {a} agents, {len(data)} JSON files'


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--openapi':
        summary = compare_lobe(sys.argv[2])
    else:
        summary = check_repository()
    print('\n'.join(err) or f'ok: {summary}')
    sys.exit(1 if err else 0)
