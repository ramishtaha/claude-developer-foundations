# Exam research and version analysis

Snapshot: **2026-12-01, Asia/Kolkata**. Scope: public sources only, no account access, no exam enrollment, no live model calls, no third-party exam questions. This is a research result, not certification advice from Anthropic.

## Findings that change the course design

1. **The December 7 update is verified by Pearson, not inferred from a blog.** The named changing exams are Associate – Foundations, Developer – Foundations, and Architect – Professional; updated guides were announced for November 17, 2026.[3]
2. **53 questions is historical for this course's default target.** The November guide gives 53 items; the December 7 guide gives 70, comprising 60 scored and 10 unidentified unscored items.[5][4]
3. **120 minutes and 720 scaled remain verified.** Both guides specify 120 minutes and 720 on a 100–1,000 scale, with $125 USD base fee and a 12-month credential.[4][5]
4. **Version strings collide.** Both PDFs print version 1.1; the effective date and URL distinguish them. Their document-control summaries differ: November registration/identification/support updates versus December revised objectives/descriptions/sample items.[4][5]
5. **Evaluation is no longer a small debugging footnote.** Its domain rises from 2.6% to 10% and explicitly includes golden sets, regression/behavior checks, defensible metrics and a judge calibrated against human labels.[4][5]
6. **Claude Code and grounding need substantive instruction.** Claude Code rises from 3.1% to 8%, adds a distinct customization/extension skill, and source-grounded answers plus not-found behavior become an explicit Prompt and Context Engineering skill.[4][5]
7. **Completion certificates and certification are different products.** The official eligibility page explains the distinction; the current FAQ restricts professional certification registration to partner organizations and recognized corporate email domains.[61][7]
8. **There is no exam-passing guarantee from a prescribed course.** The updated guide says no single required course and explicitly disclaims any resource guaranteeing a pass.[4]

## Primary exam-source chain

| Ledger ID | Publisher surface | What was actually retrieved | How used |
|---|---|---|---|
| [3] | Pearson program page | Public HTML, including update notice and five exam names | Independent primary confirmation of date and affected exams |
| [4] | Anthropic Partner Academy / Skilljar public CDN | Full 15-page PDF downloaded and text-extracted privately | Governing December 7 blueprint, format, policies |
| [5] | Same official instructor namespace on Skilljar CDN | Full 15-page PDF downloaded and text-extracted privately | November-effective historical comparison only |
| [7] | Anthropic Partner Academy FAQ | Public HTML | Eligibility, five credentials and current program logistics |
| [61] | Anthropic Partner Academy eligibility page | Public HTML | Completion-versus-certification distinction and eligibility |
| [59] | Anthropic Partner Academy Developer Foundations preparation path | Public learning objectives and prerequisites, not gated lessons | Confirm practical learning breadth; do not copy course content |
| [2] | Anthropic Partner Academy catalog | Public HTML with four credentials and older exam-guide links | Detect stale landing-page risk, not override the dated guide |

Discovery transparency: the secondary WenHao Yu article supplied the direct public CDN links.[1]
Those links were then fetched directly; the PDF bodies, not the article, supply all blueprint and exam-format claims.[4][5]
The direct PDF namespace matches the Academy's official guide-hosting instructor namespace visible in its catalog links.[2]
**Limitation:** the retrieved catalog snapshot does not itself link the updated December 7 PDF; this provenance chain is not represented as a freshly updated catalog endorsement. Pearson independently verifies that an updated Developer guide should govern December 7 and later sittings.[3]

### Exact official Developer exam PDF URLs

**December 7 onward:**

<https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf>

**November-effective / before December 7:**

<https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf>

### Content hashes from actual downloaded PDF bytes

- Updated PDF SHA-256: `4e1dc064795d19cc4a495bfb81089f259eaa324fa662a364198817cbc2bc9200`.
- November PDF SHA-256: `7d5f7a28304978261dcf396cf1c7b43f92a9bf417256799b015686e424db9f29`.

These are retrieval identities, not publisher-provided integrity signatures. Re-fetching a changed document should produce a new snapshot, not overwrite the meaning of a historical effective date.

## Domain comparison

The deltas are calculated from the two official tables and expressed in **percentage points**, not relative percentages.[4][5]

| Domain | November-effective | Dec 7 onward | Change, pp | Course consequence (our design inference) |
|---|---:|---:|---:|---|
| Agents and Workflows | 14.7% | 17% | +2.3 | Require runtime selection, SDK/harness hooks and trace-driven pattern repair |
| Applications and Integration | 33.1% | 20% | −13.1 | Preserve protocol depth but integrate generic engineering primers just in time |
| Claude Code | 3.1% | 8% | +4.9 | Give operations and extension packaging their own practical module |
| Eval, Testing, and Debugging | 2.6% | 10% | +7.4 | Add early success criteria, held-out regression sets, calibrated judge and causal diagnosis |
| Model Selection and Optimization | 16.8% | 12% | −4.8 | Teach actual selection and cost diagnosis, not memorized product trivia |
| Prompt and Context Engineering | 11.0% | 15% | +4.0 | Include long-running context repair, defensive output handling and source/not-found logic |
| Security and Safety | 8.1% | 8% | −0.1 | Keep safety cross-cutting; do not treat near-flat weight as optional |
| Tools and MCP(s) | 10.6% | 10% | −0.6 | Build tools and an MCP boundary; justify the mechanism choice |
| Total | 100% | 100% | 0.0 | Full domain coverage |

The November guide lists 25 weighted skills, including generic engineering and technical-fundamentals skills.[5]
The updated guide lists 24 named skills with domain weights only; course-local IDs in `blueprint.json` are navigation labels, **not official objective numbers or official individual skill percentages**.[4]

## Detailed objective changes, in original paraphrase

### Agents and Workflows

The old architecture/construction/pattern headings become performance-oriented runtime selection, SDK construction/hooks and trace diagnosis. Managed sandbox choice and deterministic enforcement are explicit. Teach how to select and repair a system, not simply recognize framework names.[4][5]

### Applications and Integration

The legacy six skills include requirements, systems life cycle and general software engineering. The updated four concentrate on Messages mechanics, application boundary/surface decisions, configuration/SDLC and integration resilience. Terminal stream events, distinguishing error classes, Files ingestion and prompt/model/plugin versioning are explicit.[4][5]

### Claude Code

The legacy single operation skill becomes operation plus customization/extension. A course must distinguish instructions (CLAUDE.md/Rules/Skills) from permissions and enforceable hooks, and must reason about which extension mechanism fits a team workflow.[4][5]

### Evaluation, Testing and Debugging

The legacy debugging/error-handling skill becomes evaluation design plus failure-mode diagnosis. The updated scope explicitly names calibrated LLM judges, human labels, golden sets, regression tests, behavioral checks, metrics, refusal, under-acting, context loss and format drift. Include false confidence and evaluator failure, not just a happy-path score printout.[4][5]

### Model Selection and Optimization

Four legacy skills become three: generation/model options, tier/release choice and cost diagnosis. The new emphasis asks candidates to explain observed behavior, assess model-release risk, locate the dominant cost driver, position layered/rolling cache checkpoints and quantify an optimization.[4][5]

### Prompt and Context Engineering

Three legacy skills become four; grounding/source citation is a separate named skill. Full-context versus retrieved passages must be chosen from corpus size, cost and freshness. A grounded app must return not-found rather than interpolate a plausible answer.[4][5]

### Security and Safety

Four legacy skills become three; the dedicated hooks topic is integrated into deterministic least-privilege guardrails. Credential scope is more specific: server-side proxying, workspace versus admin keys, environment separation, rotation and monitoring. Do not teach “the system prompt told it not to” as authorization.[4][5]

### Tools and MCP

Three skills remain, with more explicit response shaping, execution-side and approval decisions, MCP stdio/HTTP/authentication, and capability-mechanism selection. The choice is not always MCP: built-in/custom tools and Skills have different ownership and discovery tradeoffs.[4][5]

## Primary technical reading map

These are implementation references, not additional exam domains. The contract maps every skill to a proposed learning artifact. Source URLs, access dates, short snippets, hashes and limitations are recorded in `SOURCE-MANIFEST.md` and `source-manifest.json`.

| Topic | Read first | Deepening references | Why it belongs |
|---|---|---|---|
| Messages, state and tools | [62], [9] | [8], [63] | Read/write actual API structures; separate SDK convenience from protocol semantics |
| Streaming, stops and errors | [20], [19], [32] | Fault-injected trace exercises | Catch incomplete output and classify errors instead of blind retries |
| Structured outputs and grounding | [23], [24], [25] | Original not-found and citation-validation cases | Protect downstream code and avoid source-free assertions |
| Vision and Files | [31], [30] | Schema/type/lifecycle tests | Diagnose multi-format ingestion boundaries |
| Architecture and managed execution | [17], [28], [29] | [64], [65] | Workflow/agent/runtime decisions and deterministic controls |
| Long-lived context | [18], [41], [49] | Pruning/compaction comparison | Diagnose drift and isolate high-volume side tasks |
| Models, effort and usage | [36], [34], [35] | [33], [37] | Explain observed cost/latency/capability behavior |
| Cache and batch | [21], [22] | Layered/rolling checkpoint case studies | Measurable optimization grounded in usage |
| Evaluation and diagnosis | [38], [4] | Human-labeled golden set and trace collection | The blueprint—not a generic docs summary—sets the judge-calibration requirement |
| Claude Code operation | [43], [44], [45] | [46], [51] | Configuration, memory, permissions and non-interactive operation |
| Claude Code extension | [52], [48], [47] | [49], [50] | Select and package the right extension mechanism |
| Safety and credentials | [39], [40], [65] | Deny-path tests and sanitized runbooks | Layer defenses while keeping irreversible actions enforceably blocked |
| MCP | [53], [54], [55] | [56], [57] | Local protocol implementation, transport and authorization |

## Implementation traps discovered in the actual source bodies

- **Block completion is not message completion.** Streaming documents list content-block events, top-level message deltas, then final message_stop; usage in message_delta is cumulative. Test reconstruction across multiple blocks and truncation separately.[20]
- **Native citations plus strict structured output are incompatible in one request.** The citations page says enabling document/search-result citations with output_config.format returns 400. Keep native citation mode separate, or use explicitly application-validated source IDs rather than claim native citation support.[24]
- **Not every hook is deterministic.** Claude Code's reference includes command, HTTP, MCP, prompt and agent hooks. The presence of the word “hook” does not turn a model judgment into an executable guarantee; use a deterministic callback/policy for a hard boundary.[47][65]
- **A self-hosted sandbox is not necessarily fully local inference.** The Managed Agents environment guide says the worker executes locally while Claude determines the next tool on Anthropic's side. Distinguish data path, control plane, tools and inference in architecture diagrams.[29]
- **Agent SDK is not the Client SDK.** The current overview compares Agent SDK, CLI, Client SDK and Managed Agents by who runs the loop and what is built in. A one-call client SDK example is not an executed SDK agent.[64]
- **MCP documentation is revisioned.** The retrieved 2026-07-28 architecture documents server/discover and request metadata, and marks older roots/sampling/logging features deprecated. Do not mix that description with an older SDK's initialization handshake without a version note and actual protocol tests.[53]
- **A historical engineering article is not a current product reference.** Building Effective Agents now includes a warning that the tooling landscape changed since December 2024. Its architectural distinction remains useful, but use current SDK/managed references for implementation.[17]
- **Gateway shape is not semantic equivalence.** 9router advertises format translation; the commit-pinned converter at `971ae6389bbb9a0e19e6f099f5353cc8d30f86a6` adds `response_format` schema instructions to `systemParts` in its inspected branch.[42][89]
  That exact file is bound to SHA-256 `8acbcc9fb30be5dd5fb39ebe478de288c7ef403ca3baed445236817b78fa14d1`; this is not proof of constrained decoding, a deployed gateway revision, every route, or any future revision.[89]
- **Historical Vultr model limits are not a fresh inventory.** The fetched product PDF is marked © Vultr 2025 and gives a model-specific tool-calling limitation; current SDK/API references document both OpenAI/OpenRouter-shaped chat and an Anthropic Messages-format route.[58][84][86]
  The Messages payload is internally adapted to the chat engine, and the documentation explicitly says the models are open models, not Claude.[86][88]
  Current references, not the historical PDF, govern the documented compatibility differences; none of these paths was live-tested here.[84][88]

## Structure inspiration: inspected, not copied

The public llm_engineering repository organizes work in week folders and culminates in a later agentic project; its README also foregrounds setup, doing the exercises and usage monitoring.[10]
The public agents repository identifies a six-week code-and-deploy journey across agent frameworks, while production uses week/day entry points and a separate guides section.[11][12]

Original design choices for this course: 27 shorter lessons, nine modules, original fictional support-operations data, one cumulative capstone, full text theory in place of paid videos, explicit offline/native/compatible route labels, small checkpoint wins, retrieval practice and separated solutions. These are proposed authoring choices, not an adaptation of any copied course content.

## Verified, unverified, and intentionally not attempted

**Verified from primary documents:** December 7 boundary; updated 70/60/10 item counts; 120-minute duration; 720 scaled passing score; $125 base fee; 12-month validity; domain weights and named skills; partner eligibility policy; course-completion distinction.[3][4][7]

**Verified by actual retrieval and file checks:** full primary exam PDFs retrieved privately; source byte hashes recorded; public-safe excerpt/manifest/ledger artifacts generated; task/lesson coverage audited programmatically. See `verification.json` for final checks.

**Not verified:** the user's personal eligibility, current company partner-domain mapping, slot availability, checkout tax/discount, approval of accommodations, region-specific proctor availability, live API credentials, model outputs, actual provider spend, gateway capability parity, or operation on every Claude Code product surface. Public documentation availability does not prove account entitlement or live compatibility.

**Not attempted:** login bypass, use of exam dumps, third-party question copying, reproduction of confidential questions, paid API calls, public repository creation, git commits, or external publication. All curriculum implementation remains separate from this research.

## Sources

[1] https://yu-wenhao.com/en/blog/anthropic-claude-certifications — Claude Certified Architect & Anthropic's 5 Certifications: Cost, Format, and How to Register (2026) | WenHao Yu
[2] https://anthropic-partners.skilljar.com/page/partner-certifications — Partner Certifications
[3] https://www.pearsonvue.com/us/en/anthropic.html — Claude Certification Program | AI, Machine Learning & LLM Development
[4] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf — Claude Certified Developer – Foundations Exam Guide
[5] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946716/Claude_Certified_Developer_-_Foundations_Exam_Guide.pdf — Claude Certified Developer – Foundations Exam Guide
[7] https://anthropic-partners.skilljar.com/page/faq-certifications — FAQ - Certifications
[8] https://platform.claude.com/docs/en/api/messages.md — Messages
[9] https://platform.claude.com/docs/en/build-with-claude/tool-use/overview.md — Tool use with Claude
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
[59] https://anthropic-partners.skilljar.com/path/claude-certified-developer-foundations — Claude Certified Developer - Foundations Prep Course
[61] https://anthropic-partners.skilljar.com/page/certification-eligibility — Who can take a Claude certification exam
[62] https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md — Using the Messages API
[63] https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use.md — Define tools
[64] https://code.claude.com/docs/en/agent-sdk/overview.md — Agent SDK overview
[65] https://code.claude.com/docs/en/agent-sdk/hooks.md — Intercept and control agent behavior with hooks
[84] https://api.vultrinference.com/docs/get-started/sdks.md — Vultr Inference — SDKs and compatibility
[86] https://api.vultrinference.com/docs/reference/create-message.md — Vultr Inference — Create Message reference
[88] https://api.vultrinference.com/docs/workflows/claude-code.md — Vultr Inference — Claude Code on open models
[89] https://raw.githubusercontent.com/decolua/9router/971ae6389bbb9a0e19e6f099f5353cc8d30f86a6/open-sse/translator/request/openai-to-claude.js — 9router — OpenAI-to-Claude converter at 971ae6389bbb9a0e19e6f099f5353cc8d30f86a6
