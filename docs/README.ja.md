# IPRwise：グローバル商標・特許・WIPO知財インテリジェンス AIプラグイン（36種の読み取り専用MCPツール）

**言語 / Languages:** [English](../README.md) · [简体中文](../README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Türkçe](../README.md#türkçe)

[![IPRwise MCP connector](https://glama.ai/mcp/connectors/com.iprwise/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.iprwise/mcp)
[![HOL Guard](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fplugin%3Fslug%3Dasimokat%252Fiprwise-eklenti%26metric%3Drelease)](https://hol.org/registry/plugins/asimokat%2Fiprwise-eklenti)

**[IPRwise](https://www.iprwise.com)**（[iprwise.com/ai](https://www.iprwise.com/ai)）は、弁理士・特許法律事務所・企業の知的財産部門と、世界各国の本人確認済み知財弁護士・現地代理人をダイレクト（プラットフォーム手数料 0%）につなぐグローバル知財ネットワークです。本リポジトリは、ホスト型リモートMCPサーバー `https://www.iprwise.com/mcp` および OpenAPI 3.1 RESTブリッジを通じて、**Dify**、**Coze**、**Kimi**、**Claude**、**ChatGPT**、**Cursor**、**Google Antigravity**、**Gemini CLI / Qwen Code** に **36種の読み取り専用知財ツール**と **8種の知財実務スキル（`SKILL.md`）**、**6種のエージェント** を提供します。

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
| **LobeChat / LobeHub** | Streamable HTTP MCP サーバーとして `https://www.iprwise.com/mcp` を追加。キー不要の10個のREST関数を使うプラグインマニフェスト `lobe-plugin.json` も同梱。 |
| **DeepSeek Harness（`~/.dsh`）** | [iprwise.com/ai](https://www.iprwise.com/ai) で個人APIキー（`iprw_key_...`）を無料発行し、`powershell -ExecutionPolicy Bypass -File deepseek-harness\kur.ps1`（Windows）または `bash deepseek-harness/kur.sh`（macOS/Linux）を実行後、アプリを完全に再起動。 |

---

## 2. 収録されている36種の読み取り専用ツール

1. **各国知財制度・条約・現地代理人ディレクトリ（7ツール）：**
   - `country_ip_facts`：191の国・地域の商標・特許・実用新案・意匠の存続期間、異議申立期間、不使用取消審判の期間、在外者の現地代理人選任義務、委任状（POA：公証・アポスティーユ・署名のみ）の方式要件、出願言語を公式ソース引用付きで返却。
   - `filing_routes`：最大25カ国を一括照会し、パリ条約・PCT・マドプロ・ハーグ協定および地域知財庁（EUIPO、EPO、BOIP、EAPO、OAPI、ARIPO）の効力発生日を確認。
   - `find_attorneys` / `attorney_profile`：世界25,000名以上の知財弁護士・弁理士ディレクトリ（資格確認済みIPRwiseメンバーを優先表示）。
   - `open_tasks`（クロスボーダー知財案件の公開概要）、`ip_news`（各国特許庁の料金改定・法改正アナウンス）、`nice_2027_check`（2027年1月1日発効のニース国際分類第13版2027年テキスト変更チェック）。
2. **法定期限・官庁費用シミュレーター（3ツール）：**
   - `ip_deadline`：主要 **12庁**（`JPO`、`USPTO`、`EPO`、`EUIPO`、`CNIPA`、`KIPO`、`TR` トルコ特許商標庁、`WIPO`、`UKIPO`、`DPMA`、`CIPO`、`IPAU`）の優先権主張期限、PCT国内移行期限、オフィスアクション応答期限を土日・公式閉庁日をスキップして確定計算。
   - `official_fees`：主要 **13庁** の国内商標出願印紙代と **WIPOマドプロ出願費用（CHF）** をクラス数・指定国別に比較試算（現地代理人費用とは明確に分離）。
   - `ip_invoice_ledes_audit`：現地代理人の請求書に記載された商標の庁費用を同じ13庁の公式料金表と照合し、一致または差額を示して LEDES 1998B 形式の請求明細を出力。
3. **欧州特許庁 EPO OPS v3.2 グローバル特許・INPADOC包袋（2ツール）：**
   - `epo_patent_search` / `epo_patent_dossier`：世界1億件超の特許公報検索、書誌情報、**INPADOCパテントファミリーの主要国カバレッジ・未移行国**、および法的状態（Legal Status）イベントを公式Espacenetリンク付きで取得。
4. **米国特許商標庁 USPTO 公式データツール（5ツール）：**
   - `uspto_trademark_status`（USPTO TSDRによる米国連邦商標の最新ステータス・指定商品・審査履歴）、`uspto_trademark_proceedings`（TMA不使用取消・再審査およびTTAB審判検索）、`uspto_patent_search` / `uspto_patent_dossier`（USPTO Patent File Wrapperによる審査官情報・譲渡履歴・継続出願関係・包袋トランザクション）、`uspto_ids_sb08`（引用文献の重複を除き、IDS用様式 PTO/SB/08a-b の4区分に並べた作業用リスト）。
5. **WIPO マドプロ・ハーグ意匠・PCTデータ（13ツール）：**
   - `madrid_mark`、`madrid_refusals`（マドプロ暫定拒絶通報と応答期限）、`madrid_refusal_pack`（暫定拒絶1件ごとの対応パック：指定官庁ごとの応答期間（例：中国15日、米国6か月）に基づく応答期限、拒絶された商品・役務表示の確認、現地代理人・委任状の要件）、`madrid_office_scorecard`（指定官庁別の拒絶率・審査期間統計）、`goods_services_terms`（指定官庁で削除・補正対象となりやすい表示）、**`madrid_goods_services`（WIPO MGSライブ照会：日本語を含む24言語の公式商品・役務表示と指定官庁での受入可否）**、`madrid_top_representatives`、`competitor_filings`、`brand_expansions`、`non_use_candidates`、`hague_designs`、`pct_national_phase_leads`、`pct_applicant_tracker`。
6. **メンバー向け官庁・ウォッチングツール（6ツール）：**
   - `domain_gaps`、`madrid_renewals`、`madrid_office_leads`、`madrid_portfolio`、`mark_watch_matches`、`madrid_logo_search`（ウィーン図形分類によるマドプロ図形商標の検索）。

---

## 3. 8種のスキルと6種のエージェント

| 名称 | 用途 |
|---|---|
| `get-started` | ツールの対象範囲、最初の質問例、業務ごとのスキルの選び方。 |
| `filing-strategy` | 複数国の商標・特許・意匠の出願計画。 |
| `pre-filing-check` | 庁費用を納付する前の商標出願の事前チェック（先行商標調査ではありません）。 |
| `foreign-associate` | 海外現地代理人の選定と指示書の作成。 |
| `refusal-triage` | WIPOマドプロ暫定拒絶通報および各国オフィスアクションの検討。 |
| `ip-watch-and-leads` | 自社・競合の知財ポートフォリオ監査と官庁別ダイジェスト。 |
| `invoice-audit` | 現地代理人の請求書に記載された庁費用と公式料金表の照合、LEDES 1998B 明細。 |
| `patent-dossier` | 公開済み特許のファミリー・法的状態・米国包袋の整理と、USPTO IDS用の引用文献リスト。 |
| `filing-planner`（エージェント） | 複数国の出願計画を最初から最後まで作成し、1つの比較表にまとめる。 |
| `pre-filing-auditor`（エージェント） | 庁費用納付前に商品・役務表示、ニース2027年版、マドプロ従属性を点検する。 |
| `refusal-auditor`（エージェント） | 拒絶案件1件を最初から最後まで検討し、1つの報告書にまとめる。 |
| `foreign-associate-scout`（エージェント） | 海外現地代理人の選定、請求書庁費用照合（LEDES 1998B）、指示書案を作成する。 |
| `portfolio-watch-auditor`（エージェント） | 自社・競合のマドプロ・PCT・EPO・USPTOポートフォリオと不使用取消候補を監査する。 |
| `patent-and-uspto-examiner`（エージェント） | EPO INPADOCファミリー・法的状態、USPTO包袋・TSDR、PTO/SB/08リストを精査する。 |

エージェントは Google Antigravity、Cursor、Kimi で読み込まれます。

---

## 4. プライバシー・セキュリティ・免責事項

- **完全読み取り専用（`readOnlyHint: true`）：** ローカル実行バイナリは一切含まれず、HTTPS経由で `https://www.iprwise.com/mcp` のみを参照します。
- **クエリ本文の非保存：** 質問文やツール引数はサーバーログに保存されません（無料アカウントで1日300コールまで利用可能、UTC 00:00リセット）。
- **免責事項：** 出力される情報は公的ソースに基づくリファレンス情報であり、法的助言（Legal Advice）ではありません。実際の手続にあたっては必ず公式原簿および現地の有資格代理人にご確認ください。
- **リンク：** [AI概要・APIキー発行](https://www.iprwise.com/ai) · [プライバシーポリシー](https://www.iprwise.com/privacy) · [利用規約](https://www.iprwise.com/terms) · お問い合わせ：`info@iprwise.com`
