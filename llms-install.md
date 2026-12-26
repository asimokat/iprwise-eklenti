# IPRwise MCP server: installation guide for AI agents

IPRwise (`https://www.iprwise.com`) is a hosted remote MCP server for global brand protection and intellectual property practice (191 jurisdictions' IP rules with official sources, international filing routes, statutory deadlines, official trademark filing costs/fees, EPO Open Patent Services global patent search & INPADOC family/legal status dossiers, WIPO Madrid/Hague/PCT data, WIPO MGS goods and services wording and translations, 25,000+ IP lawyers and attorneys, and open cross-border IP requests). There is nothing to clone, build, or run locally. Do not install packages.

- Endpoint: `https://www.iprwise.com/mcp` (always include `www.`)
- Transport: Streamable HTTP
- Authorization: OAuth 2.1 + PKCE (`S256`) with Dynamic Client Registration (RFC 7591) and Client ID Metadata Documents (CIMD). Users sign in with an IPRwise account (Google, LinkedIn, Microsoft, or e-mail; a free account is enough).

## Cline

1. Open Cline's own MCP settings file. Cline reads only this file; do not create a new `cline_mcp_settings.json` in the project folder.
   - Cline 4.x (VS Code, Cursor, JetBrains, CLI): `~/.cline/data/settings/cline_mcp_settings.json` (Windows: `%USERPROFILE%\.cline\data\settings\cline_mcp_settings.json`).
   - Older Cline 3.x VS Code extension: `<editor user folder>/globalStorage/saoudrizwan.claude-dev/settings/cline_mcp_settings.json` (Windows VS Code: `%APPDATA%\Code\User\globalStorage\saoudrizwan.claude-dev\settings\cline_mcp_settings.json`).
   - If neither exists, ask the user to open it with MCP Servers → Configure → Configure MCP Servers.
2. Read the file, then add this entry under `mcpServers` and keep any existing entries:

```json
"iprwise": {
  "type": "streamableHttp",
  "url": "https://www.iprwise.com/mcp",
  "disabled": false,
  "autoApprove": []
}
```

3. Save the file. When the server asks for authorization, ask the user to click **Authenticate** for `iprwise` in Cline's MCP Servers view. An `iprwise.com` page opens in the browser: the user signs in with their IPRwise account (Google, LinkedIn, Microsoft, or e-mail) and clicks **Allow**.
4. If an MCP client cannot open a browser OAuth window (e.g., DeepSeek Harness, xAI Grok API, Groq API, n8n, LibreChat, Open WebUI), ask the user to generate a Personal MCP API Key (`iprw_key_...`) at https://www.iprwise.com/ai and pass `"headers": { "Authorization": "Bearer <key>" }` (never invent a key). Older stdio-only clients can also use `"command": "npx", "args": ["-y", "mcp-remote", "https://www.iprwise.com/mcp"]`.
5. Verify the connection: the server exposes 36 read-only tools (`country_ip_facts`, `filing_routes`, `ip_deadline`, `official_fees`, `epo_patent_search`, `epo_patent_dossier`, `uspto_trademark_status`, `uspto_trademark_proceedings`, `uspto_patent_search`, `uspto_patent_dossier`, `find_attorneys`, `madrid_mark`, `madrid_refusals`, `madrid_refusal_pack`, `open_tasks`, `madrid_goods_services`, etc.). Call `filing_routes` with `countries: ["TR"]`; the response should confirm that Türkiye has been a Madrid Protocol member since `1 January 1999`.

## Other MCP & OpenAPI clients

- **Remote MCP (`https://www.iprwise.com/mcp`):** Supports both OAuth 2.1 + PKCE (DCR & CIMD) and Personal Bearer Keys (`Authorization: Bearer iprw_key_...` generated at https://www.iprwise.com/ai) for Kimi, DeepSeek Harness, Cherry Studio, Chatbox, LobeChat, ModelScope, xAI Grok Responses API, Groq Compound/Responses API, Mistral Le Chat, Perplexity, LibreChat, Open WebUI, and n8n.
- **OpenAPI 3.1 (`https://www.iprwise.com/openapi.json`):** For non-MCP platforms (Poe, Coze, Dify, Make, LangChain, Custom GPT Actions), import `https://www.iprwise.com/openapi.json` for 10 instant zero-auth endpoints plus the 36-tool `/api/mcp/tools/{toolName}` REST bridge.

## Optional skills

The `skills/` folder of this repository holds eight skills in the Agent Skills format (`filing-strategy`, `pre-filing-check`, `foreign-associate`, `refusal-triage`, `ip-watch-and-leads`, `invoice-audit`, `patent-dossier`, and `get-started`). Copy them into the client's skills folder if it supports skills.
