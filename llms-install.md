# IPRwise MCP server: installation guide for AI agents

IPRwise (`https://www.iprwise.com`) is a hosted remote MCP server for global intellectual property practice (191 jurisdictions' IP rules with official sources, international filing routes, statutory deadlines, official trademark fees, WIPO Madrid/Hague/PCT data, 25,000+ IP attorneys, and open cross-border IP requests). There is nothing to clone, build, or run locally. Do not install packages.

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
4. If an older MCP client cannot perform Streamable HTTP OAuth directly, configure `"command": "npx"` and `"args": ["-y", "mcp-remote", "https://www.iprwise.com/mcp"]`, which opens the same browser OAuth consent page.
5. Verify the connection: the server exposes 25 read-only tools (`country_ip_facts`, `filing_routes`, `ip_deadline`, `official_fees`, `find_attorneys`, `madrid_mark`, `madrid_refusals`, `open_tasks`, etc.). Call `filing_routes` with `countries: ["TR"]`; the response should confirm that Türkiye has been a Madrid Protocol member since `1 January 1999`.

## Other MCP clients

Add `https://www.iprwise.com/mcp` as a Streamable HTTP MCP server. Clients supporting OAuth 2.1 (DCR or CIMD) open the browser sign-in automatically on first use.

## Optional skills

The `skills/` folder of this repository holds five skills in the Agent Skills format (`filing-strategy`, `foreign-associate`, `refusal-triage`, `ip-watch-and-leads`, and `get-started`). Copy them into the client's skills folder if it supports skills.
