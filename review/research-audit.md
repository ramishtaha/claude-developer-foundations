# Independent research audit

**Verdict: PASS on the requested exam facts, task map, eligibility distinction, and provider-boundary statements. FAIL on consolidated provenance completeness for the newer provider research.** No incorrect core exam/provider claim was found in the inspected passages. The provenance gap below should be closed before publication; this is not whole-course or lesson acceptance.

Read-only audit of `research/EXAM-RESEARCH.md`, `blueprint.json`, `SOURCE-MANIFEST.md`/JSON, `pedagogy.md`, and `COURSE-CONTRACT.md`. Fourteen public source bodies were independently retrieved on **2026-12-01 UTC**. No login, private deployment, credential, inference request, or paid API operation was used. Only this report was written inside the repository. No renderer/storage/CLI fixes were touched.

**Citation numbers below belong to this audit's separate ledger, not the research documents' ledger.**

## 1. Exam scope — PASS

- Pearson explicitly names **December 7, 2026** as the update boundary for Associate–Foundations, Developer–Foundations, and Architect–Professional, with updated guides announced for November 17. This is independently supported by the delivery provider, not merely a discovery article.[3]
- The freshly downloaded updated guide is **15 pages**, effective December 7, printed **v1.1**, exam **CCDV-F**. Page 3 states **70 items: 60 scored and 10 unscored**, with unscored items unidentified. It also confirms 120 minutes, scaled 720 on a 100–1,000 scale, $125 USD, and 12-month validity.[1]
- The separately downloaded November-effective v1.1 guide has **53 items**. It is correctly isolated as the historical comparison, not the default post-update blueprint.[2]
- The updated PDF's raw SHA-256 exactly reproduces the research value: `4e1dc064795d19cc4a495bfb81089f259eaa324fa662a364198817cbc2bc9200`. The legacy PDF also exactly matches: `7d5f7a28304978261dcf396cf1c7b43f92a9bf417256799b015686e424db9f29`.
- All **24 skill headings** matched their claimed pages in the independently extracted updated PDF, and their descriptions were inspected against the original paraphrases in the contract. No omitted or invented skill was found. The guide publishes domain weights, not individual skill percentages; the local D1.1–D8.3 identifiers are correctly labeled local navigation IDs.[1]

| Domain | Fresh PDF weight | Skills matched |
|---|---:|---:|
| Agents and Workflows | 17% | 3 |
| Applications and Integration | 20% | 4 |
| Claude Code | 8% | 2 |
| Eval, Testing, and Debugging | 10% | 2 |
| Model Selection and Optimization | 12% | 3 |
| Prompt and Context Engineering | 15% | 4 |
| Security and Safety | 8% | 3 |
| Tools and MCP | 10% | 3 |
| **Total** | **100%** | **24** |

Weights and skill counts above were calculated and checked programmatically, not inferred from the legacy percentages. The task-to-proposed-lesson and proposed-lesson-to-task maps are reciprocal with **zero mismatches**. That validates design coverage only, not completed teaching or lab coverage.

## 2. Eligibility and source authority — PASS, with a source conflict worth retaining

Partner eligibility is explicit in Pearson and Academy policy: certification is available to people at Claude Partner Network organizations; a recognized company-domain email is required and personal addresses do not work. Course completion certificates are distinct from the proctored certification/Credly credential. The research correctly separates these program restrictions from the guide's absence of mandatory course/credential prerequisites. Personal eligibility remains unverified.[3][4][5]

The research also correctly flags the public catalog as stale: its certification table contains four credentials while the FAQ lists five. Do not replace the dated guide with catalog text.[5][6]

**Additional caution, not a false claim in the reviewed research:** the eligibility page still describes payment at Academy followed by an emailed booking link, while the FAQ says the **November 12, 2026** SSO transition sends candidates to Pearson to schedule/pay. Future enrollment instructions should cite the newer FAQ and disclose the conflict, not copy the older checkout sequence. Current research uses the eligibility page for eligibility/completion distinctions, where the sources agree.[4][5]

The direct updated PDF is not linked by the inspected older catalog. Its exact bytes, official hosting namespace, and effective date were independently reproduced; Pearson corroborates the update. The research already discloses its secondary-link discovery and this catalog limitation rather than presenting an invented updated-catalog endorsement.[1][3][6]

## 3. Requested provider statements — PASS as documented/static findings, not live guarantees

| Inspected statement | Independent result |
|---|---|
| Vultr has a Messages-format route, not only OpenAI chat | **Confirmed:** its SDK table and endpoint reference identify `POST /v1/messages`; the reference says requests are adapted internally to the underlying chat-completions engine.[7][8] |
| Anthropic SDK/Claude Code compatibility does not mean Claude inference | **Confirmed:** Vultr explicitly says “The models are open models, not Claude.” `vultr/claude-code/<id>` is a discovery alias, not model identity proof.[7][9] |
| Vultr has meaningful native-feature gaps | **Confirmed:** automatic caching ignores `cache_control`; there is no token-counting route; Anthropic server tools and MCP connector are not offered; tool `type` is ignored and tools are ordinary functions. Thinking budgets are model-dependent, not blanket Anthropic parity.[7][8][9] |
| 9router schema translation is not a strict-output guarantee | **Confirmed for the inspected path:** `openai-to-claude.js:121–133` implements `response_format` by adding JSON/schema instructions to `systemParts`. That branch is prompt construction, not evidence of constrained decoding. The README's format-translation claim does not certify all routes, upstreams, or native features.[11][12] |
| Native citation-enabled blocks plus `output_config.format` return 400 | **Confirmed verbatim:** Anthropic's citations warning explicitly names citation-enabled `document`/`search_result` blocks and `output_config.format` (also deprecated `output_format`). The research/contract preserve this condition rather than declaring all application-level source IDs incompatible with JSON.[10] |
| Native strict output still needs refusal/truncation handling | **Confirmed:** structured-output docs name `refusal` and `max_tokens` exceptions; the compatibility docs separately say function-tool `strict` is ignored. Do not confuse that function-tool limitation with the compatibility layer's separately documented strict `response_format` support.[13][14] |

These results support the inspected prose in `pedagogy.md:155–190`, `EXAM-RESEARCH.md:125–133`, and `COURSE-CONTRACT.md:111–112,243–258`. They establish documented behavior/static code paths only. No Anthropic, Vultr, or 9router runtime compatibility was tested.

## 4. Provenance and publication checks

### PASS — existing central research pack reproduces

Actual command, from the repository root:

```sh
PYTHONDONTWRITEBYTECODE=1 python research/verify_research.py \
  --raw-dir /root/.hermes/cache/scratch/claude-course-research \
  --output /root/.hermes/cache/scratch/claude-course-verification/research-audit/verifier.json
```

Exit **0**, output: `status: PASS`, **65 registered sources**, **44 distinct substantive official documentation pages**, **65 raw-source hash/verbatim checks**, **8 domains**, **24 updated skills**, **9 proposed modules**, **27 proposed lessons**, `uncovered_tasks: []`, `full_raw_documents_in_public_research: []`.

Independently re-retrieved excerpts for the updated/legacy guides, Pearson, eligibility, FAQ, catalog, native citations, and structured outputs also matched. PDF cross-extractor comparison required transparent normalization of whitespace, ligatures, PDF private-use dash glyphs, and apostrophe glyphs; it was not source-text rewriting. Matching raw PDF byte hashes and the original-cache verbatim checks provide the stronger identity check.

No full PDF/raw/HTML source was found in public `research/`, and no repository file matched any of the fourteen freshly retrieved complete source bodies. Raw downloads and extracted full documents remain outside the repository. This is a bounded file/provenance check, not a legal clearance of every future contribution.

### R1 — MEDIUM / FAIL: newer provider evidence is outside the central manifest/verifier

**Exact locations:** `pedagogy.md:173–180,288,292–296`; central `source-manifest.json` source **58**; `verify_research.py:84–90`.

The current Vultr SDK, Messages, and Claude Code pages cited by pedagogy are **absent** from the central manifest/ledger; that pack's Vultr entry is only the explicitly historical 2025 product PDF. The exact raw 9router converter used for the schema claim is also absent; the central pack registers the repository landing page, which is not the same source body. `verify_research.py` checks citations in the contract and exam report but **does not check `pedagogy.md`**. Its successful 65-source result therefore does not certify these newer provider statements.

The statements themselves passed fresh primary-source checking.[7][8][11] This is a reproducibility/handoff gap, not evidence that they are false. `COURSE-CONTRACT.md:248,253` is cautiously correct about Vultr's older chat route but does not incorporate the newer Messages/open-model evidence from pedagogy.

**Action:** append stable central source IDs for the current provider pages and precise converter file, with access dates, short excerpts, raw hashes, limitations, and task/route mappings; extend the verifier to cover pedagogy. Alternatively explicitly maintain and verify a separate provider ledger/manifest. Preserve existing citation IDs; pedagogy's local bibliography numbers must not be merged numerically into the unrelated central namespace. The parent should reconcile the governing provider table without implying live verification.

### R2 — LOW / reproducibility improvement: pin inspected gateway source

`pedagogy.md:288` points at moving `master`. The source observed in this audit has SHA-256 `8acbcc9fb30be5dd5fb39ebe478de288c7ef403ca3baed445236817b78fa14d1`; this proves what was read, not a deployed gateway version. Record a commit-pinned upstream link and file hash when integrating the statement into permanent lesson evidence. Continue limiting the conclusion to the inspected conversion path, not all 9router structured-output routes.[11]

## 5. Evidence locations and limits

Private audit artifacts: `/root/.hermes/cache/scratch/claude-course-verification/research-audit/`.

- `retrievals.json`: fourteen actual HTTP 200 retrievals, URLs/resolved URLs, UTC retrieval times, raw hashes, byte counts, PDF page counts.
- `updated-pages.json`, `legacy-pages.json`, `*.txt`, private `*.pdf`/`*.raw`: independently fetched primary material; **do not publish these full documents**.
- `independent-checks.json`: all 24 page/heading checks, eight fresh-PDF weight comparisons, reciprocal task map, fresh excerpt comparisons, provider-manifest omissions, and public-copy checks.
- `verifier.json`: exact original-cache verification result.
- `fetch_primary.py`, `verify_independent.py`, `ledger.json`: reproducible retrieval/check logic and this report's separate source registry.

**Not evaluated:** lesson implementation, complete course originality, assessment quality, rendered UI, learner's eligibility, registration, private gateway behavior, live inference, account entitlements, price quotes, or spend. Authors are still working; none of their pending deliverables is counted as a research defect.

## Sources

[1] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf — updated
[2] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf — legacy
[3] https://www.pearsonvue.com/us/en/anthropic.html — pearson
[4] https://anthropic-partners.skilljar.com/page/certification-eligibility — eligibility
[5] https://anthropic-partners.skilljar.com/page/faq-certifications — faq
[6] https://anthropic-partners.skilljar.com/page/partner-certifications — catalog
[7] https://api.vultrinference.com/docs/get-started/sdks.md — vultr-sdks
[8] https://api.vultrinference.com/docs/reference/create-message.md — vultr-messages
[9] https://api.vultrinference.com/docs/workflows/claude-code.md — vultr-claude-code
[10] https://platform.claude.com/docs/en/build-with-claude/citations.md — native-citations
[11] https://raw.githubusercontent.com/decolua/9router/master/open-sse/translator/request/openai-to-claude.js — 9router-schema
[12] https://raw.githubusercontent.com/decolua/9router/master/README.md — 9router-readme
[13] https://platform.claude.com/docs/en/api/openai-sdk.md — native-openai
[14] https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md — native-structured
