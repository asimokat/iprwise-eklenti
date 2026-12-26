# IPRwise：全球商标、专利与 WIPO 涉外知识产权 AI 插件（36 个只读 MCP 工具）

**语言 / Languages:** [English](README.md) · **简体中文** · [日本語](docs/README.ja.md) · [한국어](docs/README.ko.md) · [Türkçe](README.md#türkçe)

[![IPRwise MCP connector](https://glama.ai/mcp/connectors/com.iprwise/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.iprwise/mcp)
[![HOL Guard](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fplugin%3Fslug%3Dasimokat%252Fiprwise-eklenti%26metric%3Drelease)](https://hol.org/registry/plugins/asimokat%2Fiprwise-eklenti)

**[IPRwise](https://www.iprwise.com)**（[iprwise.com/ai](https://www.iprwise.com/ai)）是连接品牌出海企业、专利工程师、涉外商标代理人与全球本土认证知识产权律师的智能网络。本仓库通过远程托管 MCP 服务器 `https://www.iprwise.com/mcp` 及 OpenAPI 3.1 REST 桥接，为 **Kimi（Kimi Code / Kimi Work）**、**Coze（扣子国际版）**、**Dify**、**通义千问 Qwen Code**、**DeepSeek Harness**、**Cherry Studio**、**Chatbox**、**ModelScope（魔搭 MCP 广场）**、**Claude**、**ChatGPT**、**Cursor** 与 **Google Antigravity** 提供 **36 个只读权威知识产权工具**、**8 项涉外知产技能（`SKILL.md`）**与 **6 个智能体**。

> **零幻觉保障：** 所有各国法条均附官方链接与原文引述；绝限自动跳过周末与各国专利商标局法定节假日；官费直连最新收费表；商品与服务规范译文直连 WIPO 官方 MGS 数据库（支持中文与英、日、韩、德、法、土等 24 种语言互查及目标局接受度核验）。

---

## 一、快速安装（中国及亚太主流 AI 平台）

| AI 平台 / 客户端 | 安装与连接方式 |
|---|---|
| **Kimi Code CLI / Kimi Desktop** | 在 Kimi 终端运行：`/plugins install https://github.com/asimokat/iprwise-eklenti`，然后执行 `/reload`（本仓库原生内置 `kimi.plugin.json` 与中文界面 `.kimi-plugin/locales/zh.json`）。也可直接运行：`kimi mcp add --transport http iprwise https://www.iprwise.com/mcp`。 |
| **Qwen Code（阿里通义千问 CLI）** | 运行：`qwen extensions install asimokat/iprwise-eklenti`（自动读取 `gemini-extension.json` 与 `rules/AGENTS.md`）。 |
| **DeepSeek Harness (`~/.dsh`)** | 在 [iprwise.com/ai](https://www.iprwise.com/ai) 免费生成个人密钥（`iprw_key_...`），运行 `powershell -ExecutionPolicy Bypass -File deepseek-harness\kur.ps1`（Windows）或 `bash deepseek-harness/kur.sh`（macOS/Linux），并完全重启客户端。 |
| **Dify（企业版 / 社区版 / Cloud）** | 在 **Dify Marketplace** 搜索 **`IPRwise`** 一键安装，并填入在 [iprwise.com/ai](https://www.iprwise.com/ai) 免费生成的个人 API 密钥（`iprw_key_...`）；或在自定义工具中导入 `https://www.iprwise.com/openapi.json`。 |
| **Coze（ByteDance `coze.com`）** | 在 Coze 插件商店搜索 **`IPRwise`**，或通过 **Create Plugin → Import OpenAPI** 导入完整 36 工具规范，使用 Bearer `iprw_key_...` 鉴权。 |
| **Cherry Studio / Chatbox / LobeChat / ModelScope** | 添加**远程 Streamable HTTP MCP 服务器**，URL 填写 `https://www.iprwise.com/mcp`；LobeChat 另有插件清单 `lobe-plugin.json`（10 个免密钥 REST 函数）；若客户端不支持浏览器 OAuth 2.1，可在请求头添加 `Authorization: Bearer iprw_key_...`（于 [iprwise.com/ai](https://www.iprwise.com/ai) 免费生成）。 |
| **Claude / ChatGPT / Cursor / Antigravity** | Claude 官方目录：[claude.ai/directory/connectors/iprwise](https://claude.ai/directory/connectors/iprwise) · ChatGPT 官方商店：[IPRwise on ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6add4fdcfe108191b262e938b47ad7a1) · Antigravity：`agy plugin install https://github.com/asimokat/iprwise-eklenti`。 |

---

## 二、36 个只读知识产权核心工具一览

1. **各国知产制度与海外律师名录（7 项）：**
   - `country_ip_facts`：191 个国家/地区的商标、专利、实用新型、外观设计保护期、异议期、撤三（连续不使用撤销）年限、外国申请人强制代理规定、委托书（POA 公证/海牙认证/签字）要求与申请语言（含官方链接与原文引述）。
   - `filing_routes`：单次最多 25 国并表核验《巴黎公约》、PCT、马德里议定书、海牙协定及欧盟 EUIPO、欧洲专利局 EPO、比荷卢、欧亚专利局、OAPI、ARIPO 生效日期。
   - `find_attorneys` / `attorney_profile`：全球 25,000+ 涉外商标与专利代理律师名录（通过 KYC 实名资质核验的 IPRwise 认证律师优先展示，0% 平台佣金直连）。
   - `open_tasks`：IPRwise 平台上公开的跨境知识产权案件需求摘要（脱敏安全）。
   - `ip_news`：全球各国知产局官费调整、新法生效与审查指南更新雷达（支持 9 种语言）。
   - `nice_2027_check`：2027 年 1 月 1 日生效的《尼斯分类第 13 版（2027 文本）》新增、删除、改写及跨类商品核查。
2. **法定绝限与官方规费确定性计算器（3 项）：**
   - `ip_deadline`：覆盖 **12 大知产局**（`CNIPA`、`USPTO`、`EPO`、`EUIPO`、`JPO`、`KIPO`、`TR` 土耳其专利商标局、`WIPO`、`UKIPO`、`DPMA`、`CIPO`、`IPAU`），自动跳过周末及各局官方休假/调休安排。
   - `official_fees`：测算 **13 个国家/地区知产局**本土商标申请官费，并与 **WIPO 马德里体系瑞士法郎（CHF）** 基础费、附加费及单独规费逐项对比（明确区分官费与代理费）。
   - `ip_invoice_ledes_audit`：将境外代理所账单中的商标官费与上述 13 局官方收费表比对，标明一致或差额，并生成 LEDES 1998B 账单行。
3. **欧洲专利局 EPO OPS v3.2 全球专利与同族档案（2 项）：**
   - `epo_patent_search` / `epo_patent_dossier`：检索全球 1 亿+ 专利文献，调取著录项目、摘要、**INPADOC 全球同族专利布局缺口**及 **INPADOC 法律状态事件**（附官方 Espacenet 链接）。
4. **美国专利商标局 USPTO 官方实时档案（5 项）：**
   - `uspto_trademark_status`：直连美国 USPTO TSDR 查询联邦商标序列号/注册号实时状态、权利人、代理律师、商品服务及审查历史。
   - `uspto_trademark_proceedings`：检索美国商标现代化法案（TMA）单方撤销/复审及 TTAB 异议无效程序。
   - `uspto_patent_search` / `uspto_patent_dossier`：直连美国 USPTO Patent File Wrapper 查询美国专利审查员、艺术单元、专利权转让记录（Assignments）、延续案族谱及完整审查事务记录。
   - `uspto_ids_sb08`：将引用文献去重，并按 USPTO PTO/SB/08a-b 表格的四个部分排序，作为信息披露声明（IDS）的工作稿。
5. **WIPO 马德里、海牙外观与 PCT 国际情报（13 项）：**
   - `madrid_mark`（马德里国际注册号 IRN 档案与驳回历史）、`madrid_refusals`（临时驳回与答复绝限追踪）、`madrid_refusal_pack`（单件临时驳回应对包：按驳回局自身规定的答复期限计算截止日，例如中国 15 天、美国 6 个月，并核查被驳回的商品、当地代理与委托书要求）、`madrid_office_scorecard`（各国审查局驳回率与审理周期统计）、`goods_services_terms`（各局高频删减/审查意见词条）、**`madrid_goods_services`（直连 WIPO MGS 官方商品与服务管理器：支持中文等 24 语种官方标准表述及指定局接受度逐词核验）**、`madrid_top_representatives`、`competitor_filings`（竞品近 60 天全球马德里新申请）、`brand_expansions`、`non_use_candidates`（17 国满期可提“撤三”商标筛查）、`hague_designs`（海牙国际外观设计）、`pct_national_phase_leads`（即将届满 30/31 个月进入国家阶段的 PCT 专利）、`pct_applicant_tracker`。
6. **会员管辖区监控与商机工具（6 项）：**
   - `domain_gaps`（新指定国家但尚未注册当地国别域名的品牌）、`madrid_renewals`（续展与宽展期提醒）、`madrid_office_leads`、`madrid_portfolio`、`mark_watch_matches`（近似商标监测匹配与异议绝限）、`madrid_logo_search`（按维也纳图形要素分类检索马德里图形商标）。

---

## 三、8 项技能与 6 个智能体

| 名称 | 用途 |
|---|---|
| `get-started` | 工具范围、首批提问示例，以及各类工作适用的技能。 |
| `filing-strategy` | 多国商标、专利与外观设计申请方案。 |
| `pre-filing-check` | 缴纳官费前的商标申请预检（不是近似商标检索）。 |
| `foreign-associate` | 境外当地代理人的选择与委托指示函。 |
| `refusal-triage` | WIPO 马德里临时驳回与各国审查意见的分析。 |
| `ip-watch-and-leads` | 自身或竞争对手知识产权组合审查与各局动态摘要。 |
| `invoice-audit` | 境外代理所账单中的官费与官方收费表核对，以及 LEDES 1998B 账单行。 |
| `patent-dossier` | 已公开专利的同族、法律状态与美国审查档案，以及 USPTO IDS 引用文献清单。 |
| `filing-planner`（智能体） | 从头到尾制定多国申请方案，返回一份对比表。 |
| `pre-filing-auditor`（智能体） | 缴纳官费前核查商品服务用语、尼斯 2027 与马德里中心打击风险。 |
| `refusal-auditor`（智能体） | 从头到尾处理一件驳回案，返回一份完整报告。 |
| `foreign-associate-scout`（智能体） | 筛选当地认证代理律师、核对官费账单（LEDES 1998B）并起草委托指示函。 |
| `portfolio-watch-auditor`（智能体） | 审计企业或竞争对手的马德里、PCT、EPO 与 USPTO 组合及撤三候选商标。 |
| `patent-and-uspto-examiner`（智能体） | 核查 EPO INPADOC 同族法律状态、USPTO 审查档案与 PTO/SB/08 引用清单。 |

智能体可在 Google Antigravity、Cursor 与 Kimi 中加载。

---

## 四、数据安全与隐私承诺

- **严格只读（`readOnlyHint: true`）：** 所有 36 个工具均为只读查询，不包含任何本地可执行二进制文件，不修改用户账户或监测列表。
- **不记录查询正文：** 服务器不保存提问文本与工具入参，仅记录工具名称、耗时与每日额度计数（免费账户即可使用，每日 300 次调用，UTC 00:00 重置）。
- **参考声明：** 输出内容均为附官方出处的知识产权参考信息，不构成正式法律意见；采取法律行动前请与合格的当地执业律师或专利商标代理人核实。
- **隐私政策与支持：** [AI 概览与 API 密钥](https://www.iprwise.com/ai) · [隐私政策](https://www.iprwise.com/privacy) · [服务条款](https://www.iprwise.com/terms) · 联系邮箱：`info@iprwise.com`
