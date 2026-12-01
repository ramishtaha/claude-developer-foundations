# Exam scope and authored-coverage gate

**Target:** Claude Certified Developer – Foundations (CCDV-F), guide effective **December 7, 2026**. **Research/access snapshot:** December 1, 2026. This is an independent original course, not official training, exam enrollment or a pass guarantee.

## Keep the effective-date boundary explicit

The updated exam has **70 items: 60 scored and 10 unidentified unscored**, with 120 minutes and a scaled passing standard of 720 on a 100–1000 scale. The older November-effective guide has **53 items**. Both guides print version **1.1**, so version alone does not identify scope. Do not carry legacy per-skill weights forward: the updated guide names **24 skills** and publishes domain weights, not individual skill percentages. A scaled score is not a published raw percentage-correct requirement.

Sources: [updated official guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf), [legacy guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf), [Pearson update notice](https://www.pearsonvue.com/us/en/anthropic.html). The source manifest/retrieval hashes live in `research/`; full official PDFs are not redistributed here.

## Status: all 24 skills taught and practiced; native execution partial/unverified

The **27 lessons / 9 modules** have now been independently inspected for substantive theory, original independent exercises and relevant assessment across **all 24 skills**. Content coverage is accepted, with actual scoped offline/local practice and explicitly documentation-only native walkthroughs where noted. Every row remains **partial in full native execution**; no complete native-task proficiency or learner mastery is claimed. Final content rechecks closed C01–C03 and the targeted assessment findings; see [content audit](review/content-audit.md) and [final metrics](review/content-metrics.json). The [skill-evidence record](release/skill-evidence.json) corroborates the coverage map but contains stale hashes for `examples/agent_worker.py`, `workbench/integration.py` and `workbench/mcp_common.py`; do not treat it alone as renewed final whole-tree runtime proof. Final targeted runs used current code. Generic browser fixtures remain supplemental.

`D1.1`–`D8.3` are **course-local navigation IDs**, not official task-statement numbers. Domain names/headings trace to the effective-dated guide; task descriptions and lesson mappings are original paraphrases. Domain weights describe approximate scored-item proportions, not mandatory study-time allocations.

| Domain | Updated weight | Course-local skill | Reviewed lesson mapping | Reviewed course practice; native/generalization limits remain | Status |
|---|---:|---|---|---|---|
| Agents and Workflows | 17% | D1.1 Architecture and runtime selection | 13, 26 | Decision record plus local workflow/capability gates; no live runtime comparison | Taught + practiced; scoped local execution; native unverified |
| Agents and Workflows | 17% | D1.2 Agent SDK construction and hooks | 11, 14 | Bounded custom trace and required-check design/local negatives; native SDK not run | Taught + practiced; scoped local execution; native unverified |
| Agents and Workflows | 17% | D1.3 Agent pattern diagnosis | 11, 13, 15 | Local non-progress/step/context checks; native compaction/isolation not run | Taught + practiced; scoped local execution; native unverified |
| Applications and Integration | 20% | D2.1 Messages mechanics | 02, 05, 07, 09, 11, 24 | Local typed contracts and SSE; native files/vision/thinking/cache/batch documented, not run | Taught + practiced; scoped local execution; native unverified |
| Applications and Integration | 20% | D2.2 Application boundary and surfaces | 01, 02, 06, 09, 26 | Session/schema/ownership design and local capability gate; native surfaces unverified | Taught + practiced; scoped local execution; native unverified |
| Applications and Integration | 20% | D2.3 Configuration and SDLC integration | 20 | Local scalar provenance and reproducible experiment/CI design; native merging not run | Taught + practiced; scoped local execution; native unverified |
| Applications and Integration | 20% | D2.4 Integration resilience | 07, 08, 09 | Local streaming, retry scheduling and ingestion metadata; no remote-service execution | Taught + practiced; scoped local execution; native unverified |
| Claude Code | 8% | D3.1 Claude Code operation | 19, 20 | Written operation exercises and local permission fixture; native product surfaces unverified | Taught + practiced; scoped local execution; native unverified |
| Claude Code | 8% | D3.2 Claude Code customization | 21 | Actual extension artifact checks/local hook adapter plus design; native loading unverified | Taught + practiced; scoped local execution; native unverified |
| Eval, Testing, and Debugging | 10% | D4.1 Evaluation design | 01, 04, 22, 27 | Golden-case/rubric design and corrected authored-label arithmetic; no real human/judge study | Taught + practiced; scoped local execution; native unverified |
| Eval, Testing, and Debugging | 10% | D4.2 Failure-mode diagnosis | 08, 23, 27 | Authored traces and local categories/release checks; not real-model causal measurement | Taught + practiced; scoped local execution; native unverified |
| Model Selection and Optimization | 12% | D5.1 Generation mechanics and options | 03 | Local reserve arithmetic and generation/options exercises; no native sampling experiment | Taught + practiced; scoped local execution; native unverified |
| Model Selection and Optimization | 12% | D5.2 Tier selection and release planning | 03, 23 | Binding-constraint decision and authored case-level regression arithmetic; no measured model winner | Taught + practiced; scoped local execution; native unverified |
| Model Selection and Optimization | 12% | D5.3 Cost diagnosis and optimization | 24 | Actual fictional-price worksheet/prefix comparison; native cache/batch/billing unverified | Taught + practiced; scoped local execution; native unverified |
| Prompt and Context Engineering | 15% | D6.1 Long-running context management | 15, 19 | Local context pruning/retention and written compaction/session design; native memory unverified | Taught + practiced; scoped local execution; native unverified |
| Prompt and Context Engineering | 15% | D6.2 Prompt revision | 04 | Written prompt diff/holdout design and local rule comparison; no measured prompt uplift | Taught + practiced; scoped local execution; native unverified |
| Prompt and Context Engineering | 15% | D6.3 Structured output and defensive parsing | 05 | Actual local parser/rejection checks; native constrained generation/refusal unverified | Taught + practiced; scoped local execution; native unverified |
| Prompt and Context Engineering | 15% | D6.4 Grounding and citations | 06 | Local ID resolution/not-found plus retrieval decision; native citations and semantic recall unverified | Taught + practiced; scoped local execution; native unverified |
| Security and Safety | 8% | D7.1 Injection and jailbreak defense | 25 | Authored attack proposal denied locally; no live model-resistance rate or universal safety claim | Taught + practiced; scoped local execution; native unverified |
| Security and Safety | 8% | D7.2 Guardrails and least privilege | 12, 14, 25 | Local proposal/required-check deny paths and effect checks; native executor/hook unverified | Taught + practiced; scoped local execution; native unverified |
| Security and Safety | 8% | D7.3 Keys and credentials | 18, 25 | Fictional scopes/canaries and rotation runbook; no real token verification or credential rotation | Taught + practiced; scoped local execution; native unverified |
| Tools and MCP | 10% | D8.1 Tool design and response shaping | 10, 12, 17 | Actual local lookup schema/projection/error checks; native tool-choice quality unverified | Taught + practiced; scoped local execution; native unverified |
| Tools and MCP | 10% | D8.2 MCP server development/integration | 16, 17, 18 | Real minimal legacy 2025-11-25 stdio exchange; modern discovery/HTTP/OAuth documentation-only | Taught + practiced; scoped local execution; native unverified |
| Tools and MCP | 10% | D8.3 Capability mechanism selection | 16, 18, 21, 26 | Concrete mechanism-choice exercises with local artifact/protocol checks; native interoperability unverified | Taught + practiced; scoped local execution; native unverified |

Lesson 27's final review revisits **all domains**; independent coverage was verified in the preceding instruction, practice and assessment rather than inferred from this chapter. The authoritative design details remain in [COURSE-CONTRACT.md](COURSE-CONTRACT.md).

## Narrow platform integration evidence (not full task acceptance)

The current content tree was measured at **27 lessons, 9 modules, 108 questions and 81 exercises**. The strict schema validator and real-content browser integration exercised all 27 chapters at desktop/mobile widths, including semantic theory chunks, visible authored steps/observations, first-question wrong/retry feedback, disclosures and progress controls. This is infrastructure usability evidence, not an editorial verdict on every theory claim, quiz or required skill. Workbench tests and mode labels must still be reviewed against the table above.

`python scripts/quiz_audit.py` computes answer-position and option-length indicators from current JSON; do not hardcode them or silently rotate authored choices. At the independent final retest, the 108 questions include 80 single-select and 28 multi-select; correct-index counts (zero-based, multi-select contributes each correct choice) are 0→32, 1→31, 2→36, 3→37. The rerun script reports a correct option uniquely longest in 41 questions, with at least a 10-character lead in 5. Separately, single-select correct-position counts are 19/22/19/20; 28/80 keyed answers are uniquely longest and none is at least 25% longer than every alternative. The eight targeted revised questions were independently reviewed for semantics, keys and explanations; these counts alone do not establish validity or exam readiness. These are descriptive editorial signals, not proof of balance or validity; later authored changes require rerunning the script.

## What an acceptance record must contain

For each row, record actual lesson IDs/paths, the substantive theory section, original independent exercise and quiz IDs, exact executable command, expected and observed result, negative/changed-evidence case, source IDs, runtime/version/date and verification mode. A filename, word count, coverage label or copied reference link is insufficient. Inspect correct and distractor explanations as teaching, not merely JSON validity.

Keep these modes distinct:

- **Offline deterministic execution:** actual application parsing, policy gates and arithmetic over authored inputs.
- **Local protocol execution:** a real local client/server round-trip over fictional data; no remote OAuth claim. The actual teaching subset is pinned to legacy **2025-11-25** with initialization. The researched **2026-07-28** lifecycle removes that pattern; migration reasoning is separate from executed legacy evidence.
- **Documentation-only walkthrough:** a native feature explained but not locally/provider-executed.
- **Live provider verification:** actual authorized request, exact profile/model/version/date, no secret leakage.

The four generic browser fixtures are supplemental concept checks. They do not prove streaming reconstruction, MCP, SDK hooks, Claude Code surfaces, evaluation calibration or a complete capstone. Native-only requirements must have explicit capability gates and honest unavailable/skip explanations. Vultr Messages compatibility is not Claude model identity or native semantics; see [PROVIDERS.md](PROVIDERS.md).

## Course completion, certification and eligibility

Local completion and quiz scores are self-study feedback, not an official scaled score, certificate or live Claude proficiency. The research snapshot distinguishes an Academy completion certificate from the separately proctored Pearson credential. It also reports partner-organization email eligibility restrictions despite no mandatory prior course/credential prerequisite. Eligibility, appointment, payment, accommodations and account access have not been verified for the learner.

Recheck [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications), [eligibility](https://anthropic-partners.skilljar.com/page/certification-eligibility), the effective-dated guide and Pearson notice before booking. Do not use recalled exam questions, proprietary item banks or exam dumps in course assessment. Every assessment here must remain original.
