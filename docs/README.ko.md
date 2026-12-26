# IPRwise: 글로벌 상표·특허·WIPO 지식재산(IP) AI 플러그인 (36개 읽기 전용 MCP 도구)

**언어 / Languages:** [English](../README.md) · [简体中文](../README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Türkçe](../README.md#türkçe)

[![IPRwise MCP connector](https://glama.ai/mcp/connectors/com.iprwise/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.iprwise/mcp)
[![HOL Guard](https://img.shields.io/endpoint?url=https%3A%2F%2Fhol.org%2Fapi%2Fregistry%2Fbadges%2Fplugin%3Fslug%3Dasimokat%252Fiprwise-eklenti%26metric%3Drelease)](https://hol.org/registry/plugins/asimokat%2Fiprwise-eklenti)

**[IPRwise](https://www.iprwise.com)**([iprwise.com/ai](https://www.iprwise.com/ai))는 변리사, 특허법인, 기업 지식재산(IP) 법무팀 및 해외로 진출하는 K-브랜드·기술 기업을 전 세계 검증된 현지 변리사·지식재산 변호사와 직접 연결(플랫폼 수수료 0%)하는 글로벌 IP 네트워크입니다. 본 저장소는 호스팅형 원격 MCP 서버(`https://www.iprwise.com/mcp`)와 OpenAPI 3.1 REST 브리지를 통해 **Claude**, **ChatGPT**, **Dify**, **Coze**, **Kimi**, **Cursor**, **Google Antigravity**, **Naver Whale / Chrome 브라우저** 환경에 **36개 읽기 전용 지식재산 도구**와 **8개 해외 출원·거절대응 실무 스킬(`SKILL.md`)**, **6개 에이전트**를 제공합니다.

> **할루시네이션 방지 설계:** 191개 관할권의 지식재산 법규는 공식 출처 URL 및 원문 인용과 함께 제공됩니다. 법정기한 계산기는 한국 특허청(`KIPO`)을 포함한 주요 12개청의 주말 및 공휴일 일정을 자동 반영하며, 지정상품 번역은 AI 추측 대신 **WIPO 마드리드 지정상품·서비스업 매니저(MGS)의 한국어 포함 24개 언어 공식 표기 및 지정국 수리 여부**를 실시간 조회합니다.

---

## 1. 빠른 설치 및 연동 안내

| AI 플랫폼 / 클라이언트 | 설치 및 연결 방법 |
|---|---|
| **Claude** (`claude.ai`, Desktop, Claude Code) | Anthropic 공식 커넥터 디렉터리: **[claude.ai/directory/connectors/iprwise](https://claude.ai/directory/connectors/iprwise)** 또는 Claude Code에서 `claude plugin marketplace add asimokat/iprwise-claude-eklenti && claude plugin install iprwise@iprwise` 실행 |
| **ChatGPT** | 공식 스토어 **[IPRwise on ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6add4fdcfe108191b262e938b47ad7a1)** 에서 설치 후 무료 IPRwise 계정으로 로그인 |
| **Naver Whale / Chrome / Edge / Firefox** | 브라우저 툴바에서 오프라인으로도 191개국 IP 규정, 12개청 법정기한, 13개청 관납료 및 니스 2027 개정을 즉시 확인하는 **IPRwise 브라우저 확장앱** 사용 가능 |
| **Dify (Enterprise / Cloud / Community)** | **Dify Marketplace**에서 **`IPRwise`** 검색 후 설치, [iprwise.com/ai](https://www.iprwise.com/ai) 에서 무료 발급한 개인 API 키(`iprw_key_...`) 입력 |
| **Coze (`coze.com`) / Kimi (`kimi`)** | Coze 플러그인 스토어에서 `IPRwise` 추가 또는 OpenAPI 스키마 임포트 · Kimi CLI: `/plugins install https://github.com/asimokat/iprwise-eklenti` (한국어 로케일 `.kimi-plugin/locales/ko.json` 내장) |
| **Cursor / Antigravity / Gemini CLI / Qwen Code** | Antigravity: `agy plugin install https://github.com/asimokat/iprwise-eklenti` · Gemini CLI: `gemini extensions install https://github.com/asimokat/iprwise-eklenti` · Cursor: Streamable HTTP MCP URL `https://www.iprwise.com/mcp` 추가 |
| **LobeChat / LobeHub** | Streamable HTTP MCP 서버로 `https://www.iprwise.com/mcp` 추가. 키 없이 쓰는 REST 함수 10개를 담은 플러그인 매니페스트 `lobe-plugin.json` 도 포함 |
| **DeepSeek Harness (`~/.dsh`)** | [iprwise.com/ai](https://www.iprwise.com/ai) 에서 개인 API 키(`iprw_key_...`)를 무료로 발급한 뒤 `powershell -ExecutionPolicy Bypass -File deepseek-harness\kur.ps1`(Windows) 또는 `bash deepseek-harness/kur.sh`(macOS/Linux) 실행 후 앱을 완전히 재시작 |

---

## 2. 36개 읽기 전용 지식재산 도구 요약

1. **국가별 IP 법규·조약 및 해외 현지 대리인 디렉터리 (7개):**
   - `country_ip_facts`: 191개 국가/지역의 상표·특허·실용신안·디자인 존속기간, 이의신청 기간, 불사용 취소심판 요건, 재외자 현지 대리인 선임 의무, 위임장(POA 공증/아포스티유/단순서명) 요건 및 출원 언어(공식 출처 URL 및 원문 인용 포함).
   - `filing_routes`: 최대 25개국 동시 조회로 파리조약, PCT, 마드리드 의정서, 헤이그 협정 및 지역청(EUIPO, EPO, BOIP, EAPO, OAPI, ARIPO) 발효일 확인.
   - `find_attorneys` / `attorney_profile`: 전 세계 25,000명 이상의 현지 변리사 및 IP 변호사 디렉터리(자격 검증된 IPRwise 회원 우선 표시).
   - `open_tasks`(해외 IP 업무 의뢰 요약), `ip_news`(각국 특허청 관납료·법령 개정 소식), `nice_2027_check`(2027년 1월 1일 시행 니스 국제분류 제13판 2027 개정 점검).
2. **법정기한 및 공식 관납료 계산기 (3개):**
   - `ip_deadline`: 주요 **12개청**(`KIPO`, `USPTO`, `EPO`, `EUIPO`, `JPO`, `CNIPA`, `TR` 튀르키예 특허청, `WIPO`, `UKIPO`, `DPMA`, `CIPO`, `IPAU`)의 조약 우선권 기한, PCT 국내단계 진입기한, 거절이유통지(OA) 응답기한을 주말 및 공휴일을 건너뛰어 정확히 계산.
   - `official_fees`: 주요 **13개청** 개별 국내 상표 출원 관납료와 **WIPO 마드리드 국제출원 수수료(CHF)** 를류수·지정국별로 비교 계산(현지 대리인 수수료와 명확히 구분).
   - `ip_invoice_ledes_audit`: 해외 대리인 청구서에 기재된 상표 관납료를 같은 13개청의 공식 요금표와 대조해 일치 여부나 차액을 표시하고 LEDES 1998B 청구 행을 생성.
3. **유럽특허청 EPO OPS v3.2 글로벌 특허 및 INPADOC 패밀리 (2개):**
   - `epo_patent_search` / `epo_patent_dossier`: 전 세계 1억 건 이상의 특허 문헌 검색, 서지사항, **INPADOC 글로벌 패밀리 국가별 진입 현황** 및 법적 상태(Legal Status) 이벤트를 공식 Espacenet 링크와 함께 제공.
4. **미국특허상표청 USPTO 공식 실시간 기록 (5개):**
   - `uspto_trademark_status`(USPTO TSDR 미국 연방 상표 실시간 상태 및 심사이력), `uspto_trademark_proceedings`(미국 TMA 불사용 직권취소/재심사 및 TTAB 심판 기록), `uspto_patent_search` / `uspto_patent_dossier`(USPTO Patent File Wrapper 심사관 정보, 양도이력, 계속출원 계보 및 심사 트랜잭션), `uspto_ids_sb08`(인용문헌의 중복을 제거하고 IDS용 PTO/SB/08a-b 서식의 4개 구역 순서로 정리한 작업용 목록).
5. **WIPO 마드리드·헤이그 디자인·PCT 데이터 (13개):**
   - `madrid_mark`, `madrid_refusals`(마드리드 가거절 통지 및 응답 마감일), `madrid_refusal_pack`(가거절 1건별 대응 패키지: 지정국 관청별 응답기간(예: 중국 15일, 미국 6개월)에 따른 마감일, 거절된 지정상품 표현 점검, 현지 대리인·위임장 요건), `madrid_office_scorecard`(관할청별 거절률·심사기간 통계), `goods_services_terms`(지정국별 빈발 보정/거절 상품명), **`madrid_goods_services`(WIPO MGS 실시간 조회: 한국어를 포함한 24개 언어 공식 지정상품 표기 및 지정국 수리 여부 확인)**, `madrid_top_representatives`, `competitor_filings`, `brand_expansions`, `non_use_candidates`, `hague_designs`, `pct_national_phase_leads`, `pct_applicant_tracker`.
6. **회원 관할청 및 브랜드 워치 도구 (6개):**
   - `domain_gaps`, `madrid_renewals`, `madrid_office_leads`, `madrid_portfolio`, `mark_watch_matches`, `madrid_logo_search`(비엔나 도형분류 코드로 마드리드 도형상표 검색).

---

## 3. 8개 스킬과 6개 에이전트

| 이름 | 용도 |
|---|---|
| `get-started` | 도구의 범위, 첫 질문 예시, 업무별 스킬 선택 안내. |
| `filing-strategy` | 여러 국가의 상표·특허·디자인 출원 계획. |
| `pre-filing-check` | 관납료 납부 전 상표 출원 사전 점검(선행상표 조사가 아님). |
| `foreign-associate` | 해외 현지 대리인 선정과 지시서 작성. |
| `refusal-triage` | WIPO 마드리드 가거절 통지 및 각국 거절이유통지 검토. |
| `ip-watch-and-leads` | 자사·경쟁사 IP 포트폴리오 점검과 관청별 다이제스트. |
| `invoice-audit` | 해외 대리인 청구서의 관납료와 공식 요금표 대조, LEDES 1998B 청구 행. |
| `patent-dossier` | 공개된 특허의 패밀리·법적 상태·미국 심사기록 정리와 USPTO IDS용 인용문헌 목록. |
| `filing-planner` (에이전트) | 여러 국가의 출원 계획을 처음부터 끝까지 작성해 하나의 비교표로 제공. |
| `pre-filing-auditor` (에이전트) | 관납료 납부 전 지정상품 표기, 니스 2027년판 및 마드리드 종속성 위험을 사전 점검. |
| `refusal-auditor` (에이전트) | 거절 사건 1건을 처음부터 끝까지 검토해 하나의 보고서로 제공. |
| `foreign-associate-scout` (에이전트) | 해외 현지 대리인 후보 선정, 관납료 청구서 대조(LEDES 1998B) 및 지시서 초안 작성. |
| `portfolio-watch-auditor` (에이전트) | 자사·경쟁사 마드리드·PCT·EPO·USPTO 포트폴리오 및 불사용 취소 후보 점검. |
| `patent-and-uspto-examiner` (에이전트) | EPO INPADOC 패밀리·법적 상태, USPTO 심사기록·TSDR 및 PTO/SB/08 목록 검토. |

에이전트는 Google Antigravity, Cursor, Kimi에서 로드됩니다.

---

## 4. 개인정보 보호 및 면책 고지

- **엄격한 읽기 전용(`readOnlyHint: true`):** 로컬 실행 파일이나 바이너리를 포함하지 않으며, HTTPS를 통해 `https://www.iprwise.com/mcp` 만 호출합니다.
- **질문 본문 미저장:** 사용자의 질문 텍스트와 도구 인자는 서버 로그에 저장되지 않습니다(무료 계정으로 일일 300회 호출 가능, UTC 00:00 초기화).
- **면책 고지:** 모든 출력 결과는 공식 출처에 기반한 참고 정보이며 법률 자문(Legal Advice)이 아닙니다. 권리 행사나 기한 대응 전 반드시 공식 등록원부 및 현지 자격을 갖춘 대리인을 통해 확인하시기 바랍니다.
- **안내 링크:** [AI 개요 및 API 키 발급](https://www.iprwise.com/ai) · [개인정보 처리방침](https://www.iprwise.com/privacy) · [이용약관](https://www.iprwise.com/terms) · 문의: `info@iprwise.com`
