# IPRwise：グローバル商標・特許・WIPO知財インテリジェンス AIプラグイン（32種の読み取り専用MCPツール）
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-asimokat-iprwise-eklenti-81275d0a/badge.svg)](https://www.tensorblock.co/mcp/servers/github-asimokat-iprwise-eklenti-81275d0a)


**言語 / Languages:** [English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Türkçe](README.md#türkçe)

[![IPRwise MCP connector](https://glama.ai/mcp/connectors/com.iprwise/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.iprwise/mcp)
[![HOL Guard](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fplugin%3Fslug%3Dasimokat%252Fiprwise-eklenti%26metric%3Drelease)](https://hol.org/registry/plugins/asimokat%2Fiprwise-eklenti)

**[IPRwise](https://www.iprwise.com)**（[iprwise.com/ai](https://www.iprwise.com/ai)）は、弁理士・特許法律事務所・企業の知的財産部門と、世界各国の本人確認済み知財弁護士・現地代理人をダイレクト（プラットフォーム手数料 0%）につなぐグローバル知財ネットワークです。本リポジトリは、ホスト型リモートMCPサーバー `https://www.iprwise.com/mcp` および OpenAPI 3.1 RESTブリッジを通じて、**Dify**、**Coze**、**Kimi**、**Claude**、**ChatGPT**、**Cursor**、**Google Antigravity**、**Gemini CLI / Qwen Code** に **32種の読み取り専用知財ツール**と **5種の知財実務ワークフロースキル（`SKILL.md`）** を提供します。

> **ハルシネーション防止設計：** 191法域の知財法規はすべて公式URLと原文引用付き。法定期限は各庁（JPO・USPTO・EPO・EUIPO・CNIPA・KIPO・トルコ特許庁・WIPO等）の閉庁日カレンダーを反映して算出。指定商品・役務の翻訳はAIの推測ではなく **WIPO Madrid Goods & Services Manager（MGS）の日本語を含む24言語公式データ** と指定官庁ごとの受入可否を照会します。

---

## 1. セットアップ方法（日本・グローバル主要AIプラットフォーム）

| AIクライアント / プラットフォーム | 導入・接続手順 |
|---|---|
| **Dify（エンタープライズ / Cloud / Self-hosted）** | **Dify Marketplace** で **`IPRwise`** を検索してインストールし、[iprwise.com/ai](https://www.iprwise.com/ai) で無料発行できる個人APIキー（`iprw_key_...`）を設定してください（またはカスタムツールに `https://www.iprwise.com/openapi.json` をインポート）。 |
| **Claude**（`claude.ai` / Desktop / Claude Code） | Anthropic公式コネクタディレクトリ：**[claude.ai/directory/connectors/iprwise](https://claude.ai/directory/connectors/iprwise)**、または Claude Code で `claude plugin marketplace add asimokat/iprwise-claude-eklenti && claude plugin install iprwise@iprwise`。 |
| **ChatGPT** | 公式ストア **[IPRwise on ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6add4fdcfe108191b262e938b47ad7a1)** から有効化し、無料のIPRwiseアカウントでサインイン。 |
| **Coze（ByteDance `coze.com`）** | Coze Plugin Store で **`IPRwise`** を追加、または OpenAPIスキーマをインポートして Bearer `iprw_key_...` を設定。 |
| **Kimi Code CLI / Kimi Desktop** | `/plugins install https://github.com/asimokat/iprwise-eklenti` を実行後 `/reload`（日本語ロケール `.kimi-plugin/locales/ja.json` 同梱）。 |
| **Cursor / VS Code / Antigravity / Gemini CLI** | Antigravity: `agy plugin install https://github.com/asimokat/iprwise-eklenti` · Gemini CLI: `gemini extensions install https://github.com/asimokat/iprwise-eklenti` · Cursor/VS Code: Streamable HTTP MCP URL `https://www.iprwise.com/mcp` を登録。 |

---

## 2. 収録されている32種の読み取り専用ツール

1. **各国知財制度・条約・現地代理人ディレクトリ（7ツール）：**
   - `country_ip_facts`：191の国・地域の商標・特許・実用新案・意匠の存続期間、異議申立期間、不使用取消審判の期間、在外者の現地代理人選任義務、委任状（POA：公証・アポスティーユ・署名のみ）の方式要件、出願言語を公式ソース引用付きで返却。
   - `filing_routes`：最大25カ国を一括照会し、パリ条約・PCT・マドプロ・ハーグ協定および地域知財庁（EUIPO、EPO、BOIP、EAPO、OAPI、ARIPO）の効力発生日を確認。
   - `find_attorneys` / `attorney_profile`：世界25,000名以上の知財弁護士・弁理士ディレクトリ（資格確認済みIPRwiseメンバーを優先表示）。
   - `open_tasks`（クロスボーダー知財案件の公開概要）、`ip_news`（各国特許庁の料金改定・法改正アナウンス）、`nice_2027_check`（2027年1月1日発効のニース国際分類第13版2027年テキスト変更チェック）。
2. **法定期限・官庁費用シミュレーター（2ツール）：**
   - `ip_deadline`：主要 **12庁**（`JPO`、`USPTO`、`EPO`、`EUIPO`、`CNIPA`、`KIPO`、`TR` トルコ特許商標庁、`WIPO`、`UKIPO`、`DPMA`、`CIPO`、`IPAU`）の優先権主張期限、PCT国内移行期限、オフィスアクション・暫定拒絶応答期限を土日・公式閉庁日をスキップして確定計算。
   - `official_fees`：主要 **13庁** の国内商標出願印紙代と **WIPOマドプロ出願費用（CHF）** をクラス数・指定国別に比較試算（現地代理人費用とは明確に分離）。
3. **欧州特許庁 EPO OPS v3.2 グローバル特許・INPADOC包袋（2ツール）：**
   - `epo_patent_search` / `epo_patent_dossier`：世界1億件超の特許公報検索、書誌情報、**INPADOCパテントファミリーの主要国カバレッジ・未移行国**、および法的状態（Legal Status）イベントを公式Espacenetリンク付きで取得。
4. **米国特許商標庁 USPTO 公式データツール（4ツール）：**
   - `uspto_trademark_status`（USPTO TSDRによる米国連邦商標の最新ステータス・指定商品・審査履歴）、`uspto_trademark_proceedings`（TMA不使用取消・再審査およびTTAB審判検索）、`uspto_patent_search` / `uspto_patent_dossier`（USPTO Patent File Wrapperによる審査官情報・譲渡履歴・継続出願関係・包袋トランザクション）。
5. **WIPO マドプロ・ハーグ意匠・PCTデータ（12ツール）：**
   - `madrid_mark`、`madrid_refusals`（マドプロ暫定拒絶通報と応答期限）、`madrid_office_scorecard`（指定官庁別の拒絶率・審査期間統計）、`goods_services_terms`（指定官庁で削除・補正対象となりやすい表示）、**`madrid_goods_services`（WIPO MGSライブ照会：日本語を含む24言語の公式商品・役務表示と指定官庁での受入可否）**、`madrid_top_representatives`、`competitor_filings`、`brand_expansions`、`non_use_candidates`、`hague_designs`、`pct_national_phase_leads`、`pct_applicant_tracker`。
6. **メンバー向け官庁・ウォッチングツール（5ツール）：**
   - `domain_gaps`、`madrid_renewals`、`madrid_office_leads`、`madrid_portfolio`、`mark_watch_matches`。

---

## 3. プライバシー・セキュリティ・免責事項

- **完全読み取り専用（`readOnlyHint: true`）：** ローカル実行バイナリは一切含まれず、HTTPS経由で `https://www.iprwise.com/mcp` のみを参照します。
- **クエリ本文の非保存：** 質問文やツール引数はサーバーログに保存されません（無料アカウントで1日300コールまで利用可能、UTC 00:00リセット）。
- **免責事項：** 出力される情報は公的ソースに基づくリファレンス情報であり、法的助言（Legal Advice）ではありません。実際の手続にあたっては必ず公式原簿および現地の有資格代理人にご確認ください。
- **リンク：** [AI概要・APIキー発行](https://www.iprwise.com/ai) · [プライバシーポリシー](https://www.iprwise.com/privacy) · [利用規約](https://www.iprwise.com/terms) · お問い合わせ：`info@iprwise.com`
