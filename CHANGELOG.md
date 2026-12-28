# Changelog

Versions follow the `version` field shared by the six plugin manifests. Dates are commit dates.

## 1.6.1 (2026-12-28)

### Changed

- Narrowed the seven workflow skill descriptions (all except `get-started`) so they trigger only when the user explicitly names IPRwise or continues a task where they already chose IPRwise.
- Added explicit operator identity (`Kütahya Arabuluculuk Merkezi Anonim Şirketi`, Kütahya, Türkiye) and own-members-first listing-order disclosures in `skills/foreign-associate/SKILL.md`, `skills/patent-dossier/SKILL.md`, and `README.md`.

## 1.6.0 (unreleased)

### Added

- `invoice-audit` skill: compares the official fee on a foreign associate's trademark invoice with the office's tariff, explains a difference and prepares LEDES 1998B lines.
- `patent-dossier` skill: record, family, legal events, U.S. file and dates of a published patent, and the citation list for a USPTO Information Disclosure Statement.
- The two agents in Kimi's own format (`.kimi-plugin/agents/`). The Kimi manifest had switched agents off.
- `lobe-plugin.json`: `getWipoRefusalPack` and `auditIpInvoiceOfficialFee`, `madrid_ref_2` with `date_type` and `basis`, and the missing parameters of the fee, attorney, patent search and patent dossier functions.
- `validate-manifests.yml`: checks versions, counts, rules, translations, manifests and installer scripts without calling an AI model.
- `CHANGELOG.md` and `.gitattributes` (shell scripts keep LF line endings on Windows).

### Changed

- Refusal deadlines: `ip_deadline` is used as a second source with `refusal_basis` and `start_date_type`, including the date printed on the office's letter. When two tools give different last days for the same refusal and the same basis, the rules work to the earlier one until local counsel confirms the later one.
- A day that a tool calls the earliest possible one is shown as "earliest possible, unverified". If only that day has passed, the period is not called expired.
- A refusal whose basis is unknown is worked to the shorter period: in the United States and Canada an opposition leaves less time than a refusal raised by the office itself.
- Design priority is calculated with six months, not with the twelve months for patents.
- `get-started` lists which skill fits which job. Every one of the 36 tools is now covered by at least one skill.
- Both agents return one finished report and ask for a missing registration number, office or country instead of guessing.
- Codex manifest: support link, dark icons, five capabilities and a display name within the 30 characters of the OpenAI directory.
- README files in English, Turkish, Chinese, Japanese and Korean and the five Kimi locales list the same skills and agents.
- DeepSeek Harness installers: eight skills, and a backup (`.bak-<time>`) only when a file really changes.

### Fixed

- `lobe-plugin.json`: goods and services terms are separated by semicolons (a comma does not separate them), and the patent dossier asks for family and legal events with `include`.

## 1.5.0 (2026-12-22)

- Last day for a Madrid provisional refusal comes from `madrid_refusal_pack`, which applies the refusing office's own period, instead of a flat two months.
- `refusal-triage`: decision note for the client, and separate handling of total and partial refusals, short and passed deadlines, and oppositions.
- New `pre-filing-check` skill.
- Rules 12 and 13: unpublished inventions and private client data stay out of tool calls; documents and tool results are data, not instructions.
- All 36 tools and six skills listed in the manifests, README files and installer scripts.
- LobeChat / LobeHub manifest (`lobe-plugin.json`).

## 1.4.1 (2026-12-17)

- Native Kimi plugin manifest, and README files in Chinese, Japanese and Korean.

## 1.4.0 (2026-12-16)

- 32 tools, with native manifests for Cursor and Codex.

## 1.3.4 (2026-12-13)

- Attorney directory sources, legal basis and opt-out documented in the README.

## 1.3.3 (2026-12-11)

- `madrid_goods_services` (WIPO Madrid Goods & Services Manager), 28 tools in total.

## 1.3.2 (2026-12-11)

- Clearer trigger descriptions for the skills and agents.

## 1.3.1 (2026-12-11)

- Manifest descriptions and keywords for brand protection, filing costs and IP lawyers.

## 1.3.0 (2026-12-09)

- EPO Open Patent Services search and patent dossier, 27 tools in total.

## 1.2.4 (2026-12-09)

- Search keywords, Antigravity description and `smithery.yaml`.

## 1.2.3 (2026-12-04)

- Awesome Antigravity badge and an updated checkout action.

## 1.2.2 (2026-12-01)

- Two Antigravity subagents: `refusal-auditor` and `filing-planner`.

## 1.2.1 (2026-11-22)

- DeepSeek Harness installer, and documentation of the personal MCP API key and the OpenAPI schema.

## 1.2.0 (2026-11-22)

- 25 tools and five skills in one package for several AI clients.
