# Developer Foundations — course contract

**Research snapshot:** 2026-12-01 (Asia/Kolkata). **Primary target:** Claude Certified Developer – Foundations, CCDV-F, **effective December 7, 2026**. This is an independent, original, text-first learning project, not an Anthropic course, an official certification, or a promise of passing. The updated guide is the authority for scope; product documentation supplies implementation detail.[4]

**Status:** design/research contract, not a claim that lessons or live integrations are implemented. Lesson numbers below are proposed course-local identifiers. Other contributors should reconcile their implementation to the coverage requirements rather than silently claim this plan is completed.

## 1. Version boundary: do not build against the wrong exam

Pearson explicitly announces that Associate – Foundations, Developer – Foundations, and Architect – Professional change on **December 7, 2026**, and instructs candidates testing on or after that date to use updated guides.[3]
Our default December learning path targets the updated Developer exam, with a clearly labeled historical comparison only for a sitting before December 7.[3][4][5]

| Property | Before Dec 7: November-effective guide | Dec 7 onward: updated guide |
|---|---|---|
| Printed version | 1.1, effective November 2026 | 1.1, effective December 7, 2026 |
| Questions/items | 53 | **70: 60 scored, 10 unscored**, not identified |
| Format | Multiple-choice and multiple-response; required selection count stated | Scenario-based multiple-choice; required selection count stated |
| Time | 120 minutes | 120 minutes |
| Passing standard | 720, scaled 100–1,000 | 720, scaled 100–1,000 |
| Base fee | $125 USD | $125 USD |
| Credential validity | 12 months | 12 months |
| Sources | [5], pp. 1, 4 | [4], pp. 1, 3 |

Both PDFs call themselves **version 1.1**. Version number alone is therefore insufficient: record the effective date, source URL, and content hash. The November guide has 25 weighted skills; the updated guide has 24 named skills and domain weights but **does not assign individual skill weights**.[4][5] Do not carry legacy skill percentages into the updated blueprint. A scaled passing score is not a published raw percentage-correct requirement.[4]

### Certification is not course completion

Claude Academy course completion plus a quiz yields a **certificate of completion**; a Claude certification is a **proctored Pearson exam** with a separate credential and Credly badge.[61]
Public study access does not create exam eligibility: the current certification FAQ restricts registration to Claude Partner Network organizations, using a recognized company-domain partner email; personal addresses do not work.[7]
The updated guide states no mandatory credential/course prerequisites, which must not be misread as removing the program's partner eligibility restriction.[4][7]

The FAQ and Pearson enumerate five exams, including Developer – Professional.[3][7]
A public Partner Academy catalog snapshot still lists four and links older guides; use effective-dated PDFs plus Pearson's update notice rather than assuming every landing page is synchronized.[2][3][4]
We have not verified the learner's partner eligibility, booking, payment, accommodations, or exam appointment. Exam prices, policies, and guides must be rechecked before registration.

## 2. Authoritative domains and measured tasks

Weights below are approximate proportions of **scored exam items**, not prescribed study-time allocations.[4] The short task summaries are original paraphrases; titles retain the guide's names for traceability. **D1.1–D8.3 are course-local IDs**, not official task-statement numbers. The updated guide uses unnumbered skill headings.[4]

| Domain | November weight | Updated weight | Required course coverage |
|---|---:|---:|---|
| D1 Agents and Workflows | 14.7% | **17%** | D1.1–D1.3 |
| D2 Applications and Integration | 33.1% | **20%** | D2.1–D2.4 |
| D3 Claude Code | 3.1% | **8%** | D3.1–D3.2 |
| D4 Eval, Testing, and Debugging | 2.6% | **10%** | D4.1–D4.2 |
| D5 Model Selection and Optimization | 16.8% | **12%** | D5.1–D5.3 |
| D6 Prompt and Context Engineering | 11.0% | **15%** | D6.1–D6.4 |
| D7 Security and Safety | 8.1% | **8%** | D7.1–D7.3 |
| D8 Tools and MCP (legacy: Tools and MCPs) | 10.6% | **10%** | D8.1–D8.3 |
| **Total** | **100%** | **100%** | All tasks, not just dominant domains |

Source: November guide pp. 5–9; updated guide pp. 4–8.[5][4]

### D1 — Agents and Workflows

- **D1.1 Architecture and Runtime Selection:** choose workflow versus agent from requirements, error tolerance, and auditability; choose orchestration, subagents, and self-hosted versus managed sandboxed runtime. Evidence: a decision record with alternatives and failure constraints.[4]
- **D1.2 Agent SDK Construction and Hooks:** build or repair SDK definitions and custom loops/harnesses; ensure mandatory actions happen in deterministic code/hooks, not merely because a prompt asks. Evidence: tool trace and negative enforcement tests.[4]
- **D1.3 Agent Pattern Diagnosis:** identify missing termination, isolation, memory, or context-management patterns from a faulty trace. Evidence: minimal reproduction, diagnosis, corrected trace.[4]

Implementation anchors: effective-agents engineering guidance, Agent SDK and SDK hooks.[17][64][65]
Managed-runtime detail is additionally grounded in [28][29].

### D2 — Applications and Integration

- **D2.1 Messages API Mechanics:** construct correct messages and tool turns; handle streaming, vision, thinking, caching, structured output, stop reasons, and realtime/batch selection. Evidence: request/response contracts and protocol tests.[4]
- **D2.2 Application Boundary and Surface Behavior:** reason about instructions on different Claude surfaces, content crossing trust boundaries, schemas, and session choices. Evidence: a boundary diagram and cross-surface capability table.[4]
- **D2.3 Configuration and SDLC Integration:** determine the effective configuration across CLAUDE.md, settings.json, model/prompt versions, dependencies, and CI environments. Evidence: reproducible config audit plus versioned prompt regression.[4]
- **D2.4 Integration Resilience:** diagnose malformed streaming handling, retry/fallback error classification, timeouts, and Files API ingestion defects. Evidence: fault-injected tests and safe recovery logic.[4]

Implementation anchors: Messages guide, streaming and API errors.[62][20][19]
Reference, Files and vision detail: [8][30][31].
Stop-reason handling: [32].

### D3 — Claude Code

- **D3.1 Claude Code Operation:** operate sessions and permissions on CLI, desktop, IDE, web, and mobile; understand instruction hierarchy, settings, headless/streaming operation, and built-in commands. Evidence: configuration reasoning tests plus an explicitly labeled actual-surface walkthrough where available.[4]
- **D3.2 Claude Code Customization and Extension:** select, author, and package Skills, plugins, Rules files, hooks, subagents, or slash commands for a repeatable workflow. Evidence: a small extension package with mechanism-selection rationale.[4]

Implementation anchors: operation, settings and extension comparison.[43][44][52]
Memory, permissions and hook references: [45][46][47].
Skills, subagents and plugins: [48][49][50].
Headless mode: [51].
Surface coverage must be marked documented, locally tested, or unavailable; never imply every UI was exercised.

### D4 — Eval, Testing, and Debugging

- **D4.1 Evaluation Design:** turn a quality objective into golden sets, regression and behavioral tests, defensible metrics, and an LLM judge calibrated against human labels. Evidence: held-out cases, rubric, disagreement analysis, and report.[4]
- **D4.2 Failure-Mode Diagnosis:** distinguish integration defects from hallucination, refusal, under-acting, context loss, format drift, and inconsistency; choose a causal recovery rather than a cosmetic retry. Evidence: categorized failures and targeted fixes.[4]

Implementation anchor: success criteria and evaluation design, read alongside the updated blueprint's explicit judge-calibration requirement.[38][4]

### D5 — Model Selection and Optimization

- **D5.1 Generation Mechanics and Model Options:** explain tokens, context, sampling/non-determinism, thinking, and effort as causes of observable behavior. Evidence: annotated experiments and explicit limits on conclusions.[4]
- **D5.2 Model Tier Selection and Release Planning:** justify quality/latency/cost tradeoffs under binding constraints; regression-test model changes. Evidence: measured comparison rather than a universal “best model” claim.[4]
- **D5.3 Cost Diagnosis and Optimization:** identify dominant cost drivers, place single/layered/rolling cache breakpoints, choose batches and budgets, and calculate impacts. Evidence: usage-based cost worksheet, cache trace, and budget assertions.[4]

Implementation anchors: models, thinking and effort.[36][34][35]
Token counting, pricing and caching: [33][37][21].
Batch processing: [22].
Exact model IDs, prices, beta headers and API versions are date-sensitive: pin them in tested examples rather than treating a historical tutorial's defaults as current.

### D6 — Prompt and Context Engineering

- **D6.1 Context Management for Long-Running Sessions:** diagnose bloat/drift and choose compaction, pruning, subagent isolation, or a fresh session. Evidence: controlled before/after context trace.[4]
- **D6.2 Prompt Revision:** use regression failures to improve clarity, instruction placement, examples, output constraints, and input sanitization. Evidence: prompt diff plus held-out result comparison.[4]
- **D6.3 Structured Output and Defensive Parsing:** combine schema/response validation and safe fallback parsing without trusting confident text. Evidence: invalid, truncated, refusal, missing-field and unexpected-type tests.[4]
- **D6.4 Grounding and Source Citation:** answer from supplied material with traceable citations and an explicit not-found outcome; choose full context versus retrieval from corpus size, cost, and freshness. Evidence: citation audit, absent-answer case, and retrieval decision.[4]

Implementation anchors: context engineering, compaction and prompt engineering.[18][41][25]
Output references: [23][24].
**Do not combine native citation-enabled document/search-result blocks with `output_config.format` in one request:** the retrieved citations docs explicitly say this combination returns 400.[24]
Use separate supported paths or application-level validated citation identifiers, and label which one is taught.

### D7 — Security and Safety

- **D7.1 Prompt Injection and Jailbreak Defense:** trace exposure from untrusted content and layer defenses against leakage and unintended actions. Evidence: adversarial corpus with blocked side effects.[4]
- **D7.2 Deterministic Guardrails and Least Privilege:** enforce sensitive/destructive boundaries with application authorization, restrictive tools, and deterministic hooks. Evidence: deny-path tests that remain effective when the model proposes a forbidden action.[4]
- **D7.3 API Key and Credential Handling:** keep credentials server-side; distinguish workspace and admin scope; separate environments and demonstrate rotation/access monitoring. Evidence: sanitized configuration, redaction tests, and key-lifecycle runbook.[4]

Implementation anchors: injection guidance, API-key management and permissions.[39][40][46]
A model-based prompt hook or classifier is not itself a deterministic security boundary; use executable checks and authorization for guarantees.[47][65][4]

### D8 — Tools and MCP

- **D8.1 Tool Design and Response Shaping:** build clear function schemas/descriptions, concise actionable results, errors, client/server execution choice, approvals, and an efficient tool set. Evidence: schema validation and recovery tests.[4]
- **D8.2 MCP Server Development and Integration:** author and connect tools, resources and prompts; choose stdio versus HTTP and handle authentication. Evidence: real local protocol round-trip plus documented remote-auth design.[4]
- **D8.3 Capability Mechanism Selection:** choose built-in tool, custom tool, Skill or MCP from capability location, ownership, discovery and invocation. Evidence: decision matrix applied to several concrete needs.[4]

Implementation anchors: tool definitions and MCP architecture/server tutorial.[63][53][54]
Protocol references: transport, authorization and security guidance.[55][56][57]
MCP examples must declare their protocol revision; this research uses the retrieved **2026-07-28** documentation, not an unlabeled draft.[53][55]

## 3. Learning architecture: 9 modules, 27 lessons

The curriculum below is our original design. It borrows only organizational ideas—numbered modules/days, visible projects, setup guides and practice—from Ed Donner's public repositories, not their teaching prose, code, notebooks, project data, or paid videos.[10][11][12]

Each module advances **one coherent capstone**: a support-operations workbench that reads original fictional product policies and tickets, produces source-grounded triage, looks up synthetic orders through a read-only tool, and prepares—not sends—an action proposal. A sensitive action remains impossible without application authorization. No real customer data, payment system, inbox, or production credentials are required.

### M1 — First win and the mental model

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 01. A working ticket triage in five minutes | Run an explicitly synthetic offline fixture; inspect input → request → response → validated result | D2.2, D4.1 |
| 02. Messages are a protocol, not a chat transcript | Build a stateless multi-turn request; compare raw HTTP to the client SDK | D2.1, D2.2 |
| 03. Tokens, models and thinking budgets | Estimate a request budget; justify a model/effort choice and describe non-determinism | D5.1, D5.2 |

### M2 — Prompt and output engineering

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 04. Revise a prompt from failures | Improve a weak triage prompt with explicit instructions, placement and examples | D6.2, D4.1 |
| 05. Make the output safe for code | Reject malformed/truncated/refused output and validate a schema | D6.3, D2.1 |
| 06. Answers with evidence, including “not found” | Compare full-context and retrieval routes; verify original policy citations | D6.4, D2.2 |

### M3 — Integration that survives failure

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 07. Reconstruct a complete stream | Assemble multi-block SSE; distinguish block-end, message-end and truncation | D2.1, D2.4 |
| 08. Retries are a policy, not a reflex | Classify invalid/auth/rate/overload/timeout failures; cap retries and preserve traces | D2.4, D4.2 |
| 09. Files, images and application boundaries | Validate ingestion types/lifecycle, inspect image/file request shapes, protect sessions | D2.1, D2.2, D2.4 |

### M4 — Useful tools under hard limits

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 10. Design an order lookup the model can use | Implement a precise schema, description, minimal result and recoverable errors | D8.1 |
| 11. Own the tool loop | Correlate tool IDs/results, preserve turns, cap iterations and detect non-progress | D1.2, D1.3, D2.1 |
| 12. Approval is code | Add authorization and deny unsafe action proposals independent of model instructions | D7.2, D8.1 |

### M5 — Workflow, agent, SDK and memory

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 13. Choose the smallest reliable architecture | Implement a bounded workflow; compare a dynamic agent and runtime alternatives | D1.1, D1.3 |
| 14. Build an Agent SDK worker with hooks | Inspect SDK events and enforce a required check outside model discretion | D1.2, D7.2 |
| 15. Keep a long job coherent | Prune noisy tools, isolate a subtask, compare compaction and fresh-session criteria | D1.3, D6.1 |

### M6 — MCP as a reusable boundary

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 16. Understand host, client, server and transport | Trace tools/resources/prompts and choose stdio versus Streamable HTTP | D8.2, D8.3 |
| 17. Ship a local MCP order service | Run a real deterministic local client/server tool round-trip with synthetic data | D8.2, D8.1 |
| 18. Design remote access without leaking tokens | Explain auth, minimal scopes and remote threats; compare MCP to other mechanisms | D8.2, D8.3, D7.3 |

### M7 — Claude Code as an engineering tool

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 19. Operate sessions, memory and permissions | Inspect instruction loading and safe modes; contrast documented product surfaces | D3.1, D6.1 |
| 20. Make configuration reproducible | Resolve scopes/precedence, pin dependencies/model/prompt revisions, add CI checks | D2.3, D3.1 |
| 21. Package a repeatable workflow | Select and author a Skill, rules, hook and subagent; explain plugin packaging | D3.2, D8.3 |

### M8 — Prove quality; then optimize

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 22. Golden cases and calibrated judges | Separate deterministic tests from quality evals; compare judge labels to human labels | D4.1 |
| 23. Diagnose traces and model regressions | Distinguish transport/model/context/tool failures and defend a release decision | D4.2, D5.2 |
| 24. Optimize the measured bottleneck | Analyze input/output/cache usage, layered/rolling breakpoints, batching and budgets | D5.3, D2.1 |

### M9 — Secure delivery and readiness

| Lesson | Visible result | Main task coverage |
|---|---|---|
| 25. Threat-model the complete workbench | Attack untrusted policies/tool results; exercise deny paths and credential lifecycle | D7.1, D7.2, D7.3 |
| 26. Run the right capability on the right route | Audit provider compatibility; distinguish custom harness, Agent SDK, managed runtime and cloud platforms | D1.1, D2.2, D8.3 |
| 27. Capstone review and independent readiness | Demonstrate the full build; diagnose unseen failures; complete original scenario assessments | All domains; especially D4.1, D4.2 |

### Required theory depth without long videos

Every lesson must include these authoring elements. The times are design targets, not mandatory productivity claims:

1. **Start here:** one concrete outcome, prerequisites, a tiny 3–5 minute win, and a copyable command with expected structure—not an invented live response.
2. **Theory in three interruptible chunks:** typically 5–8 minutes each; explain *why it works*, protocol/data flow, choices and counterexamples. Include diagrams/tables where they reduce effort. A link is an optional reference, not a replacement for explanation.
3. **Worked example:** original fictional data, annotated code, a correct result and at least one failure. Explicitly identify which behavior is simulated.
4. **Guided core lab:** 15–25 minutes, checkpoints, assertions, common errors and recovery; every step names the file and current directory.
5. **Independent exercise:** a changed requirement, acceptance criteria, layered hints, then a separately located explained solution. No copying an official sample or third-party exam question.
6. **Recall:** short retrieval questions and one original scenario with why each alternative succeeds or fails. Do not present course quiz scores as equivalent to the official scaled exam score.
7. **Resume point:** a “stop here” checkpoint and a next action that requires no reconstruction of previous context. Put optional deep dives after the core finish line.
8. **Evidence:** task IDs, source citations and an explicit mode label (offline contract test, local protocol execution, live model experiment, or documentation-only walkthrough).

Basic Python/JSON/HTTP/Git material must be supplied as just-in-time original primers. It supports integration work rather than consuming most of the updated exam path. Security and evaluations recur from the first module; they are not reserved for a final appendix.

## 4. Capstone progression and acceptance

These are course acceptance criteria to implement and test, not results already achieved:

- **M1–M2:** local ticket-to-triage path; valid schema; unsupported policy question yields not-found; source IDs resolve into original policy documents.
- **M3:** multi-block streaming reconstruction; errors remain errors; partial output is never silently marked complete; ingestion rejects unsupported types.
- **M4:** read-only order lookup and safe action draft; schema errors recover; loop budget terminates; deny-path tests prove an unauthorized write never executes.
- **M5:** documented architecture decision; SDK/harness boundary explicit; noisy context reduced while required facts remain; required checks enforceable.
- **M6:** local MCP discovery/invocation is an actual protocol execution; auth is separately scoped and not “tested” by a static JSON example.
- **M7:** safe, reviewable project settings and extension package; precedence examples distinguish instructions from enforced permissions.
- **M8:** held-out golden set, deterministic unit/integration tests, judge calibration exercise, model/prompt regression report, and usage-based optimization decision.
- **M9:** threat model and sanitized runbook; capability audit for each chosen provider; final original scenario review covering all 24 tasks.

Record commands, versions, test results and capability skips. Claim course implementation complete only when the corresponding artifacts and checks exist. Reading this contract or passing mock fixtures is not proof of live Claude proficiency.

## 5. Offline determinism versus live capabilities

| Route | What it may prove | What it must not claim |
|---|---|---|
| Offline fixtures | Parsing, routing, schema validation, retry classification, budget enforcement, metric arithmetic, policy gates | Actual model quality, live API compatibility, true cache hits, provider billing, production security |
| Local MCP execution | Real local host/client/server discovery and tool calls against synthetic data | Remote OAuth, cloud networking or Claude desktop integration unless actually tested |
| Anthropic native API | Actual Messages semantics and supported features **when exercised with valid access** | That every model supports every option, or that an account has all beta services |
| Vultr inference | Documented OpenAI/OpenRouter-shaped `POST /v1/chat/completions` and Anthropic Messages-format `POST /v1/messages`; selected open-model capabilities remain conditional.[84][86] | Native Claude inference, Anthropic cache-breakpoint/server-tool/MCP semantics, or equivalent Claude certification coverage just because an Anthropic SDK works.[84][88] |
| 9router | Tested gateway transport and translation for the selected upstream/model | Native feature equivalence or preserved Anthropic errors/stop reasons without protocol-level evidence |
| Claude Code / Agent SDK | Actual harness/config/hook behavior only on the installed, exercised version | Equivalent behavior on all UI surfaces from a CLI-only demonstration |
| Managed Agents | Architecture and execution-environment reasoning; live session only if separately authorized and available | A local mock being a hosted session or a self-hosted sandbox implying all inference is local |

Current Vultr SDK/API references document both OpenAI/OpenRouter-shaped chat and Anthropic Messages-format routes; the Messages request is adapted to its underlying chat-completions engine, not evidence of Claude inference.[84][86]
Vultr explicitly says its models are open models, not Claude; `vultr/claude-code/<id>` is a discovery alias, not Claude model identity.[88]
The documented Messages differences include automatic caching that ignores `cache_control`, no token-counting route, and no Anthropic server tools or MCP connector; thinking support depends on the selected model.[84][86][88]
The older primary PDF remains historical evidence only; its chat route and exclusive model-specific tool limitation must not override the current compatibility reference.[58][84]
The 9router repository describes format translation; that is a reason to probe, not proof of semantic parity.[42]
Static inspection of `open-sse/translator/request/openai-to-claude.js` lines 121–134 at commit `971ae6389bbb9a0e19e6f099f5353cc8d30f86a6` shows `response_format` converted into schema/JSON instructions in `systemParts`.[89]
This claim is bound to retrieved file SHA-256 `8acbcc9fb30be5dd5fb39ebe478de288c7ef403ca3baed445236817b78fa14d1`, not a claim of constrained decoding, deployed-gateway behavior, every conversion path, or future revisions.[89]
The Agent SDK documentation explicitly distinguishes SDK, client SDK, CLI and Managed Agents.[64]
Managed Agents documentation distinguishes the sandbox choice from the service's control plane and model inference.[29]

Implementation must expose a capability matrix with **supported / unsupported / unverified**, per provider **and model**, for text, tool rounds, streaming events, schema output, usage fields, caching, batch, citations, files/vision and thinking. Unsupported features fail visibly or skip with an explanation; they never silently downgrade into fabricated native success. A generic route may teach transferable engineering, but native Anthropic labs remain separately identified.

No credentials are required to complete the offline learning path. Live calls must be opt-in, budget-capped, use environment-based server-side secrets and sanitized logs, and report real provider/SDK/model identifiers. There is no automatic fallback to a paid service or different provider. A transport failure must not be replaced by a plausible model response. Do not embed personal endpoints, credentials, account cookies or customer content in the public repository.

## 6. Publication, attribution and update policy

All lesson prose, assessments, fixtures, diagrams and capstone code should be original. Link official documentation; quote only short evidence excerpts. Do not publish complete retrieved official PDFs, copied Academy notes, proprietary videos, exam dumps, or recalled live questions. The exam guide itself prohibits disclosure/reproduction of confidential exam content; this project does not seek it.[4]

Public-safe provenance lives in `research/`: a citation ledger, source manifest, short evidence snippets, blueprint mapping, and version analysis. Complete raw retrievals are deliberately stored **outside the repository** at `/root/.hermes/cache/scratch/claude-course-research/`; this scratch cache is ephemeral, so public metadata records the URL, retrieval date and SHA-256 to support later independent retrieval.

Before publishing an exam-readiness claim, recheck the effective-dated guide and Pearson notice; re-run capability probes for features actually demonstrated; verify all task IDs have substantive theory, practice and assessment coverage; and keep native-vs-compatible distinctions visible. No exam enrollment or live-model access was performed during this research.

## Sources

[2] https://anthropic-partners.skilljar.com/page/partner-certifications — Partner Certifications
[3] https://www.pearsonvue.com/us/en/anthropic.html — Claude Certification Program | AI, Machine Learning & LLM Development
[4] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf — Claude Certified Developer – Foundations Exam Guide
[5] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf — Claude Certified Developer – Foundations Exam Guide
[7] https://anthropic-partners.skilljar.com/page/faq-certifications — FAQ - Certifications
[8] https://platform.claude.com/docs/en/api/messages.md — Messages
[10] https://github.com/ed-donner/llm_engineering — GitHub - ed-donner/llm_engineering: Repo to accompany my mastering LLM engineering course · GitHub
[11] https://github.com/ed-donner/agents — GitHub - ed-donner/agents: Repo for the Complete Agentic AI Engineering Course · GitHub
[12] https://github.com/ed-donner/production — GitHub - ed-donner/production: Repo for my course on Generative AI and Agentic AI in Production · GitHub
[17] https://www.anthropic.com/engineering/building-effective-agents — Building effective AI agents \ Anthropic
[18] https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents — Effective context engineering for AI agents \ Anthropic
[19] https://platform.claude.com/docs/en/api/errors.md — Claude API errors
[20] https://platform.claude.com/docs/en/build-with-claude/streaming.md — Streaming messages
[21] https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md — Prompt caching
[22] https://platform.claude.com/docs/en/build-with-claude/batch-processing.md — Batch processing
[23] https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md — Structured outputs
[24] https://platform.claude.com/docs/en/build-with-claude/citations.md — Citations
[25] https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview.md — Prompt engineering overview
[28] https://platform.claude.com/docs/en/managed-agents/overview.md — Claude Managed Agents overview
[29] https://platform.claude.com/docs/en/managed-agents/choosing-an-environment.md — Choosing an agent environment
[30] https://platform.claude.com/docs/en/build-with-claude/files.md — Files API
[31] https://platform.claude.com/docs/en/build-with-claude/vision.md — Vision
[32] https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md — Stop reasons and fallback
[33] https://platform.claude.com/docs/en/build-with-claude/token-counting.md — Token counting
[34] https://platform.claude.com/docs/en/build-with-claude/thinking.md — Thinking
[35] https://platform.claude.com/docs/en/build-with-claude/effort.md — Effort
[36] https://platform.claude.com/docs/en/models/overview.md — Models overview
[37] https://platform.claude.com/docs/en/about-claude/pricing.md — Pricing
[38] https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md — Define success criteria and build evaluations
[39] https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md — Mitigate jailbreaks and prompt injections
[40] https://platform.claude.com/docs/en/manage-claude/api-keys.md — Developer API keys
[41] https://platform.claude.com/docs/en/build-with-claude/compaction.md — Compaction overview
[42] https://github.com/decolua/9router — GitHub - decolua/9router: Unlimited FREE AI coding. Connect Claude Code, Codex, Cursor, Cline, Copilot, Antigravity to FREE Claude/GPT/Gemini via 40+ providers. Auto-fallback, RTK -40% tokens, never hit limits. · GitHub
[43] https://code.claude.com/docs/en/overview.md — Overview
[44] https://code.claude.com/docs/en/settings.md — Settings files and precedence
[45] https://code.claude.com/docs/en/memory.md — How Claude remembers your project
[46] https://code.claude.com/docs/en/permissions.md — Configure permissions
[47] https://code.claude.com/docs/en/hooks.md — Hooks reference
[48] https://code.claude.com/docs/en/skills.md — Extend Claude with skills
[49] https://code.claude.com/docs/en/sub-agents.md — Create custom subagents
[50] https://code.claude.com/docs/en/plugins/overview.md — Plugins overview
[51] https://code.claude.com/docs/en/headless.md — Run Claude Code programmatically
[52] https://code.claude.com/docs/en/features-overview.md — Extend Claude Code
[53] https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md — Architecture overview
[54] https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server.md — Build an MCP server
[55] https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md — Overview
[56] https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/index.md — Authorization
[57] https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices.md — Security Best Practices
[58] https://docs.vultr.com/public/doc-assets/pdfs/collection_item/products-serverless-inference-management.pdf — Vultr Serverless Inference — Management (historical product PDF)
[61] https://anthropic-partners.skilljar.com/page/certification-eligibility — Who can take a Claude certification exam
[62] https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md — Using the Messages API
[63] https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use.md — Define tools
[64] https://code.claude.com/docs/en/agent-sdk/overview.md — Agent SDK overview
[65] https://code.claude.com/docs/en/agent-sdk/hooks.md — Intercept and control agent behavior with hooks
[84] https://api.vultrinference.com/docs/get-started/sdks.md — Vultr Inference — SDKs and compatibility
[86] https://api.vultrinference.com/docs/reference/create-message.md — Vultr Inference — Create Message reference
[88] https://api.vultrinference.com/docs/workflows/claude-code.md — Vultr Inference — Claude Code on open models
[89] https://raw.githubusercontent.com/decolua/9router/971ae6389bbb9a0e19e6f099f5353cc8d30f86a6/open-sse/translator/request/openai-to-claude.js — 9router — OpenAI-to-Claude converter at 971ae6389bbb9a0e19e6f099f5353cc8d30f86a6
