# Learning-design and provider-boundary research

**Research/access date: 2026-12-01 (UTC).** Scope: public reference-course structure, original learning architecture, and documented provider differences. This is a recommendation note, not an implemented course, clinical advice, an inference benchmark, or a claim of provider certification. All retrieved sources in the Sources section were accessed on this date. Citation numbers now use the central `research/ledger.json`; the original 28-entry local bibliography is preserved as a provenance mapping in `source-manifest.json`. No credentials, private endpoints, paid lessons, or private course resources were accessed; nothing was published.

## 1. Executive decisions

- **Teach Claude natively; generalize deliberately.** Make Anthropic Messages the reference protocol for Claude-specific lessons. Offer an explicitly narrower OpenAI-compatible route for transferable engineering exercises. Protocol compatibility, model identity, feature semantics, and observed quality are separate dimensions.
- **Important current finding:** Vultr's public inference documentation now describes both OpenAI/OpenRouter-style routes and an Anthropic Messages-format route. Its documentation explicitly says the underlying models are open models, **not Claude**, and identifies missing Anthropic capabilities. Do not describe Vultr as either “Claude hosting” or “OpenAI-only.”[84][86][88]
- **Make the first useful result credential-free and browser-only.** A local deterministic exercise should teach an actual decision, not merely animate a prerecorded success. Python is the second path; paid inference is an optional extension.
- **Keep the depth; reduce the unit of activation.** Present one 10–20-minute mission at a time, with expandable theory and a deeper chapter beside it. Do not turn “ADHD-friendly” into shallow summaries or an assertion of clinically proven effectiveness.
- **Adopt project progression, not reference-course content.** Borrow the architectural idea of progressive projects and inspect–change–run learning; author the explanations, examples, fixtures, tasks, rubrics, diagrams, and code independently.

## 2. What the reference courses actually show

### Ed Donner: `llm_engineering`

The README frames the course as eight weeks, describes projects building on one another toward a final autonomous-agent solution, and explicitly tells learners to run notebook cells, inspect objects, and modify the code. It also introduces an immediate Ollama activity before the full development-environment setup and offers a Colab alternative.[66]

The public tree has `week1` through `week8`, separate foundational `guides`, platform setup/troubleshooting material, notebook labs, explicit early-week exercise notebooks, later application code, evaluation directories, and community contributions. This supports an observation of progressive notebook-to-application organization, not a claim that every lesson has equivalent assessment coverage.[68]

Specific inspected samples:

| Public sample | Observed learning pattern | Original-course adaptation recommended |
| --- | --- | --- |
| Week 1 exercise notebook | A short open-ended build task asks learners to demonstrate API familiarity through a useful application.[74] | Keep transfer tasks, but add explicit acceptance tests, a hint ladder, and a “what changed?” explanation. |
| Week 5 day 1 | Starts a domain-specific question-answering application with a deliberately simple retrieval approach and then a chat interface.[75] | Start with a small visible baseline before introducing a more abstract retrieval system. Avoid claiming retrieval itself guarantees factual accuracy. |
| Week 8 day 1 | Shows a multi-part capstone itinerary and substantial deployment/token/secret setup alongside the project.[76] | Keep a concrete capstone itinerary; move infrastructure setup to an optional lane so it cannot block core learning. |
| Shared setup guide | Includes Git, editor, package/environment setup, and platform-specific troubleshooting.[73] | Supply a tested Python path, but do not require it for the first mission. Do not repeat advice to disable security controls as a course default. |

The README links external course resources and a lecture platform, and the first agents lab calls itself an interactive companion to lectures. **Design inference:** these are valuable reference repositories, but the new course should not assume its reader also has a narrator or paid video explaining the missing steps.[66][77]

### Ed Donner: `agents`

The inspected README describes a six-week agent-engineering course spanning OpenAI Agents SDK, CrewAI, LangGraph, Google ADK, Pydantic AI, and MCP, with separate platform setup guides and a warning about API spend and lower-cost alternatives.[67]

The actual tree groups content into foundations, OpenAI, CrewAI, LangChain/LangGraph, other agent frameworks, and MCP. It also separates guides, setup, app code, coursework/reference material, and community contributions.[69]

The first foundations notebook interleaves prerequisites, environment feedback, explanations, executable cells, and a later exercise; the inspected MCP notebook progresses from discovering server tools to handing tools to an agent, with explicit process/platform troubleshooting.[77][78]

**Design judgment:** preserve the progression from inspectable primitives to a working project. Do not copy a multi-framework tour into a Claude foundations course merely to look extensive. First teach a bounded tool loop without a framework; later compare what an SDK or framework automates. Separate protocol, orchestration, permission, deployment, and UI concerns.

### What was not established

This inspection does **not** establish learning-outcome superiority, ADHD-specific effectiveness, full accessibility, exercise correctness, universal no-cost completion, or the completeness of either repository without accompanying instruction. No paid course material was inspected. Repository/code observations above are static inspection, not executions or live-provider tests.

## 3. Proposed delivery architecture — recommendations, not empirical claims

### Two navigation layers, one source of truth

1. **Mission desk:** one current objective; a concrete scenario; one visible next action; fixture/live badge; optional time estimate; “resume here.”
2. **Deep book:** original prose covering the mechanism, terminology, trade-offs, counterexamples, failure cases, diagrams, annotated traces, and further experiments. Missions link into exact sections, not out to a documentation scavenger hunt.

Each concept needs an adequate explanation **inside** the course. Put one or two current primary-source links at the bottom for verification and maintenance, not as a substitute for teaching. Keep documentation-dependent API details in small versioned callouts so updates do not require rewriting the conceptual chapter.

Use stable mission IDs rather than calendar days. Modules are a map, not a deadline. Let a learner study several missions in one sitting or stop after one without penalty.

### Mission contract

A mission should contain:

- **Outcome:** “Given this trace, you can identify who executes the tool.”
- **Prerequisites:** exact earlier concepts, plus an inline refresher.
- **One-minute orientation:** what exists, what is broken, and the visible artifact to finish.
- **Prediction:** a choice, short explanation, or expected state *before* revealing an outcome.
- **Action:** inspect a transcript, change a parameter, repair a small function, or make a design decision.
- **Feedback:** actual fixture/test evidence; why this result follows; why the nearest plausible alternative fails here; when that alternative would be appropriate.
- **Perturbation:** change one relevant condition and predict again.
- **Transfer:** a small unfamiliar case without the scaffolding.
- **Exit ticket:** one short verbal explanation and one observable artifact.
- **Resume card:** last state, next action, how to reset only this exercise.
- **Expandable depth:** mechanism, counterexample, production implications, and optional provider-specific experiment.

The default rhythm is **predict → act → inspect → explain → change one thing**. Proposed time estimates are guidance, not countdowns or failure criteria.

### Hint ladder and solutions

Use four learner-controlled disclosures:

1. Point to the relevant evidence or concept; no implementation.
2. Ask the discriminating question or identify the failing invariant.
3. Give pseudocode or a partial worked step.
4. Reveal a full explanation and reference implementation only on explicit request.

Allow an attempt before hints and answers. Do not punish accessibility needs or lock the answer behind a timer. Record assistance neutrally: `independent`, `hint-used`, `solution-reviewed`, `rechecked`. A later unaided variant is stronger evidence than checking a “completed” box after opening the solution.

In public GitHub content, hidden answers are **concealed for learning, not secret**: `<details>` or a separate solutions path prevents accidental spoilers but cannot provide secure examination. Keep reference solutions out of the default student starter file.

### Re-entry and attention design

- Persist the last meaningful action, not merely the last visited page. Make progress exportable and resettable by mission.
- After any gap, show: “Your place is saved. Next: inspect the highlighted tool call.” Add a brief refresher and a normal task; no catch-up queue.
- Track completed skills and optional minutes, never streaks, guilt messages, missed-day totals, or a curriculum restart.
- Provide an always-available five-minute re-entry variant: read one trace, make one prediction, save the next action.
- Default to one column, short paragraphs, readable code, keyboard-operable controls, reduced motion, and no forced audio/video.
- Keep theory collapsible but searchable and printable. Preserve the learner's place when opening depth or a hint.
- Do not interrupt a productive session with compulsory celebrations, points, or nags. Prefer specific feedback about evidence and reasoning.

These are design requirements tailored to the stated preference; this note makes no medical treatment or learning-efficacy claim.

## 4. Recommended learning progression

This is a delivery scaffold to combine with the separate scope research, not a complete authored syllabus. Each block should contain small guided missions, an independently attempted transfer task, and a deeper chapter.

| Block | Core decision to learn | Concrete artifact | Mandatory failure/contrast |
| --- | --- | --- | --- |
| 0. Start without setup | Is this inference, a fixture, or ordinary program logic? | Annotated request/result card | A deterministic fixture cannot establish model quality. |
| 1. Messages and context | Which information must this request contain? | Small conversation builder | Missing history, conflicting instructions, truncated output. |
| 2. Prompting and task contracts | What counts as success for this task? | Prompt plus evidence-based rubric | A fluent but unsupported answer. |
| 3. Structured results | Does parseable mean correct or authorized? | Extraction validator | Valid JSON with wrong facts; refusal; incomplete result. |
| 4. Client tool calls | Who chooses, validates, executes, and returns the result? | Read-only lookup tool loop | Unknown tool, invalid arguments, mismatched result ID. |
| 5. Bounded agents | Should another turn run? | Traceable loop/state machine | Repeated call, duplicate side effect, exhausted budget. |
| 6. Grounding and retrieval | Is there enough evidence to answer? | Small corpus search plus sourced answer | Irrelevant evidence, contradiction, injected document. |
| 7. Claude-specific features | What is native here, and what needs a capability check? | Native request/trace explainer | Cache assumptions, unsupported server tool, incompatible route. |
| 8. Reliability and economics | Retry, repair, stop, or ask? | Error policy and usage report | Authentication failure, rate limit, overload, partial stream. |
| 9. Evaluation | What evidence would justify the claim? | Versioned test set and regression report | Prompt overfitting; syntax pass with task failure. |
| 10. Integrations and MCP | Which boundary and permission does this integration add? | Tool-schema comparison and bounded local integration | Discovery is not authorization; tool output is untrusted. |
| 11. Capstone and handoff | Can another developer reproduce and audit this? | Application, tests, threat model, operating guide | Unsupported provider feature and safe degraded mode. |

Suggested **first mission**, entirely original: a fictional library desk receives a request about an item. Learners predict whether an assistant's `tool_use` block has already changed inventory. They inspect the executor trace, see that only application code performs a tool action, repair ID correlation in a fixture, and repeat with an invalid item ID. Finish with a fresh trace and a verbal explanation of the trust boundary. This teaches the documented client-tool round trip without needing an account.[9]

Do not ask learners to memorize exact generated prose. Assess structural invariants, interpretation of evidence, and defensible decisions instead.

## 5. Explicit exercise modes and test obligations

### Browser-only foundation

The proposed static site must work without a key, sign-in, package installation, or network request for a mission's logic. Ship the corpus, traces, expected outcomes, and deterministic state transitions with the course. A browser action must really evaluate the selected input or changed evidence; a slideshow of success screenshots is not a lab.

Label it **“Deterministic training fixture — no model request, no spend.”** State the simplifying assumption beside it. Example: “This fixture returns a fixed tool request to teach validation; it does not predict what a model will choose.”

Possible original browser tasks: reorder a tool transcript; distinguish data from instructions; select a retry action from status/headers; allocate an output budget; repair a schema using structured controls; compare evidence before and after a retrieval change.

### Runnable Python path

Require only the standard library for initial offline exercises and tests. Make the first task a real small repair with a failing starter and tests, not a copied solution with blanks in comments. Add SDK dependencies only for optional live tasks. Provide tested commands separately for supported operating systems; do not require a particular paid editor or GPU.

Every exercise specification should define:

- Input/output contract, exact JSON types, and allowed failure signals.
- Starter that executes but fails at least one intended behavioral test.
- Reference solution that passes all authored tests.
- Boundary pairs: same input except for one decisive change.
- Tests independent of the student's implementation; no “assert True” or reference-answer echo.
- Expected observable results; explain what they establish and what they do not.
- Reproducible fixture provenance and a statement that any synthetic trace was authored, not captured from a provider.

A guided browser exercise and a Python exercise can teach the same invariant without pretending to run the same interpreter. If an embedded Python runtime is added later, test the actual runtime and be explicit about initial asset-download requirements.

### Live extension

Label **“Real provider request — sends your prompt to this provider; may incur charges.”** Display the route, requested model, known capabilities, limits, and unknowns *before* consent. Secrets belong in the learner's local environment or an explicitly trusted local backend, never committed files or a shared static course page.

Course progress must distinguish **offline engineering demonstrated**, **native API concept understood**, and **live provider verified**. Offline completion is valuable but is not evidence of real-model behavior. A denied or unavailable live feature should lead to an honest skip/degraded-mode explanation, not fabricated inference output.

## 6. Provider facts and parity limits

### The essential distinctions

The official tool documentation distinguishes application-executed client tools from Anthropic-executed server tools, and identifies the `tool_use` / `tool_result` round trip for client tools.[9]

Anthropic's OpenAI SDK compatibility documentation itself recommends the native API for the full feature set and describes limitations: function-tool `strict` is ignored, system/developer messages are hoisted and concatenated, many unsupported fields are ignored, and prompt caching is not supported through that compatibility layer.[72]

Native structured outputs and strict tool use are documented features, but refusal and output-token exhaustion remain cases where the result may not match the requested schema. Therefore, “schema-constrained” must not become “always parseable, always correct, always safe.”[23]

### Practical matrix

“Documented” below means the retrieved source describes it; **none of these paths was live-tested in this research**.

| Route / service | Documented capability | Do not infer | Course treatment |
| --- | --- | --- | --- |
| Anthropic native Messages | Client/server-tool distinction and native tool blocks; native structured outputs; explicit prompt-cache controls.[9][23][21] | Every feature works with every selected model, account, SDK version, or configuration. | Authoritative Claude-specific track; check current feature/model documentation. |
| Anthropic's OpenAI compatibility layer | Chat-compatible route with documented limitations, including ignored tool `strict` and message hoisting.[72] | Full native parity because the upstream is Anthropic. | Optional translation lesson, not the default Claude integration. |
| Vultr OpenAI-compatible chat | Official SDK docs support OpenAI client use and identify an OpenRouter-shaped chat response; reasoning is returned as `reasoning` and finish reasons are normalized.[84] | The response's model quality or feature set is OpenAI's or Claude's. | Transferable chat exercises; provider-specific parsing/capability checks. |
| Vultr Anthropic-format Messages | `/v1/messages`, `input_schema`, typed content, tool results, streaming, and model-dependent thinking controls.[86] | That using the Anthropic SDK means using Claude. | Optional compatibility comparison; label the actual open model. |
| Vultr Anthropic-specific gaps | Automatic caching ignores `cache_control`; no token-counting route; Anthropic server tools and the MCP connector are not offered; built-in tool type is ignored and tools become ordinary functions.[84][86][88] | Native cache-breakpoint semantics, hosted execution, or Anthropic thinking semantics. | Unsupported lessons use explicit fixtures or the native track; never silently substitute. |
| 9router public upstream | README describes routing/fallback and format translation; source contains a `/v1/messages` route and OpenAI/Claude translators.[70][79][89][81] | A version, route, selected upstream, or feature has been certified by Anthropic. | Optional gateway profile; pin version/upstream, disable silent fallback for evaluation, then test exact features. |

Vultr's documented Claude Code model aliases are for gateway model discovery; the documentation explicitly says these models are not Claude. Preserve the actual model identity in every course result, including when a model ID contains `claude-code`.[88]

For 9router, static inspection of `open-sse/translator/request/openai-to-claude.js`, lines 121–134, at commit `971ae6389bbb9a0e19e6f099f5353cc8d30f86a6` shows `response_format` converted into schema/JSON instructions added to `systemParts`.[89]
The exact retrieved file SHA-256 is `8acbcc9fb30be5dd5fb39ebe478de288c7ef403ca3baed445236817b78fa14d1`; the manifest binds the excerpt and claim to that hash. This is not evidence of constrained decoding, a deployed gateway revision, all conversion paths, or behavior of any future revision.[89]

The upstream also includes tests describing mixed-provider foreign server-tool blocks being removed during normalization. These tests are evidence of translation complexity and intended behavior, **not a test suite run or a universal capability guarantee**.[82]

Do not use the older Vultr Python tutorial as the sole capability authority. It describes a simpler chat integration; the current API's own compatibility guide and OpenAPI document expose materially broader routes and explicit caveats.[71][83][84]

### Capabilities that remain unsupported or unverified here

- **Unsupported in the proposed portable adapter:** hosted web search/code execution, Anthropic cache controls, Files/Batches APIs, native citations, native thinking/signature behavior, and provider-managed MCP. They belong in named native extensions or separate integrations.
- **Not documented as Anthropic-equivalent on Vultr:** native strict tool/structured-output guarantees and all native API features not explicitly documented there. Absence of evidence here is not a claim that every schema-output capability is impossible.
- **Unverified for any particular 9router deployment:** exact upstream identity, capabilities, retained fields, accounting accuracy, security controls, or complete feature parity. No private deployment was inspected.
- **Unverified by this research:** any model's current account availability, response quality, runtime latency, live inference correctness, or exact cost for completing the proposed course.

## 7. Narrow adapter boundary — proposed design

Implement **two transports, not one universal Claude emulator**:

1. `AnthropicNative`: native request/response types for the Claude-specific path. Preserve ordered content blocks, tool IDs, stop reasons, and provider metadata rather than flattening everything into text.
2. `OpenAICompatible`: deliberately portable text/chat and optional client-function calls. Vultr and 9router are configuration profiles, not new promises of parity. Their Anthropic-compatible routes can be studied separately without making them a third universal abstraction.

A proposed portable request needs only: provider profile, requested model ID, initial instructions, text history, optional client-function declarations/results, explicit output cap, timeout, and retry policy. Omit temperature, seed, JSON-mode guarantees, thinking, and native controls from the common denominator unless a named capability and tested mapping support them.

A proposed result needs: actual/unknown model identity, text, validated client-call requests, finish status, usage with nullable unknown fields, request ID when available, raw provider metadata, and warnings for any lossy conversion. Preserve native fields separately. Do not manufacture missing usage counts or claim requested model equals actual model when a router cannot expose that.

Capability records should separate:

- `documented`: provider source URL, route, source access date, feature/model conditions.
- `observed`: test ID, provider/version/model, time, pass/fail, exact evidence.
- `unknown`: not checked or unavailable.

Use semantic capabilities such as `client_tools`, `streaming_text`, `native_strict_tool_inputs`, `native_schema_output`, `native_cache_controls`, `hosted_search`, `token_counting`, `vision`, and `provider_mcp_connector`. A single `supports_tools` flag is too broad.

**Fail closed:** a lesson that requires `native_cache_controls` should explain why it cannot run on the selected profile. Never silently turn caching into a no-op or a strict schema into “please output JSON.” A portable fallback may validate and reject ordinary JSON, but must not be named constrained decoding.

The application—not either transport—owns tool allowlisting, schema validation, authorization, confirmation, execution, ID correlation, output bounds, stop conditions, and audit logging. The model's requested tool action is not permission to execute it. This boundary follows the documented division between the model's tool request and application-side execution.[9]

Required adapter contract tests: text extraction with non-text blocks; unknown tool; malformed input; duplicate tool-call ID; result-ID mismatch; refusal; truncation; incomplete stream; missing usage; unavailable feature; authentication failure; retryable failure; changed/fallback model identity. Use authored wire fixtures, not fabricated claims of captured API responses.

## 8. Safety and cost defaults — proposed policy

- **Default offline.** No background inference, telemetry containing learner text, automatic model downloads, or surprise account creation.
- **Require explicit live opt-in per session.** Show provider/model and prompt destination. Use synthetic course data only; never suggest sending employer/customer data to finish a lab.
- **Set budgets in code.** For initial non-thinking text labs, propose a modest output cap such as 512 tokens, one in-flight request, a bounded wall-clock timeout, and no implicit retries. A thinking lesson must declare its separate reasoning/output allowance; do not apply the small beginner cap blindly.
- **One retry layer.** Configure SDK retries explicitly, then teach bounded retries with transient-error examples. Anthropic currently documents automatic SDK retries by default, so an unnoticed SDK policy can multiply an application's own loop.[19]
- **No unlimited agents.** Set maximum model turns, tool invocations, bytes of tool output, and a monetary ceiling where reliable pricing/accounting is available. Stop on repeated identical actions or exhausted budgets. Unknown pricing disables a claimed hard monetary guarantee; use conservative call/token limits and warn plainly.
- **Treat output limits as necessary.** Vultr documents a large default chat output allowance when no explicit cap is sent; its thinking tokens are included in billed output tokens.[85][87]
- **Do not promise cancellation refunds.** A timeout or disconnected stream is not evidence that no server work occurred. This research did not establish provider cancellation/billing semantics.
- **Keep tools boring initially.** Read-only lookups; synthetic files; no shell, purchases, outbound messages, account changes, or arbitrary URLs. Later mutation labs require an explicit confirmation boundary and an idempotency exercise.
- **Treat retrieved material as untrusted.** Anthropic's guidance identifies indirect prompt injection in documents/tool outputs and recommends isolation of untrusted content, least privilege, sandboxing, and red-team testing.[39]
- **Do not claim prompt-only protection.** Grade the deterministic authorization boundary, not whether a model happened to ignore an attack once.
- **No bypass curriculum.** Optional router examples use lawfully obtained keys and documented integration paths. Do not teach subscription/token extraction, credential reuse, quotas evasion, or claims of unlimited free service from promotional README wording.
- **Keep reproducibility.** Pin dependencies and course revisions; document model/API assumptions and recheck dates. Do not embed changing prices, model names, or protocol versions in the permanent conceptual narrative.

## 9. Capstone: a bounded library operations assistant

**Original proposed scenario:** a fictional library assistant answers policy questions from a small bundled corpus, checks catalog availability with read-only tools, and prepares—but cannot silently commit—a reservation proposal. Documents include distractors and an adversarial instruction. No real patrons or external services are required.

Deliver it in re-enterable increments:

1. Establish a plain lookup baseline and define success/failure examples.
2. Add an evidence-citing answer path that can abstain.
3. Add catalog lookup with argument validation and ID-correlated results.
4. Add bounded multi-turn control and readable traces.
5. Add a reservation **proposal** and separate confirmation/execution boundary in a synthetic store.
6. Exercise injection, insufficient evidence, duplicate action, truncation, and rate-limit scenarios.
7. Add an optional live provider profile with a visible capability report; native-only features remain visibly native-only.
8. Produce a regression report, cost assumptions, threat model, limitations, and a handoff another learner can run.

Capstone acceptance should test that unsupported actions cannot execute, stale/invalid confirmations fail, evidence is traceable, missing information leads to an appropriate stop, duplicate requests do not duplicate mutations, and budgets terminate the loop. Rubric dimensions: **explain**, **build**, **debug**, **evaluate**, **operate safely**. A successful fixture run earns the offline engineering claim only; a native/live verification badge requires separate observed evidence.

## 10. Acceptance checklist for the parent implementation

- [ ] One credential-free browser mission works before installation.
- [ ] Every mission includes original explanation, prediction, action, specific feedback, changed evidence, and an exit artifact.
- [ ] Every important concept has depth, a counterexample, and a transfer task inside the repo.
- [ ] Hints and solutions are intentional disclosures, not unavoidable spoilers.
- [ ] Python starters are genuinely runnable and behaviorally incomplete; solutions and boundary tests are exercised.
- [ ] Fixture/live/synthetic/captured provenance is visible and truthful.
- [ ] Provider, protocol, actual model, capability, and observed verification are separate fields.
- [ ] Vultr's Anthropic compatibility is acknowledged without calling its open models Claude.
- [ ] 9router claims are pinned/documented, not treated as native guarantees.
- [ ] All native-only lessons have explicit requirements and honest fallback/skip behavior.
- [ ] Safety, output/turn/retry/cost controls are executable tests rather than prose promises.
- [ ] Re-entry resumes the saved action; no streaks or catch-up punishment.
- [ ] Public attribution acknowledges inspiration without copying lesson text, scenarios, or code.
- [ ] Official references carry access/recheck dates; core teaching does not require leaving the course.

## Sources

[9] https://platform.claude.com/docs/en/build-with-claude/tool-use/overview.md — Tool use with Claude
[19] https://platform.claude.com/docs/en/api/errors.md — Claude API errors
[21] https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md — Prompt caching
[23] https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md — Structured outputs
[39] https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks.md — Mitigate jailbreaks and prompt injections
[66] https://raw.githubusercontent.com/ed-donner/llm_engineering/main/README.md — Ed Donner llm_engineering — README
[67] https://raw.githubusercontent.com/ed-donner/agents/main/README.md — Ed Donner agents — README
[68] https://api.github.com/repos/ed-donner/llm_engineering/git/trees/main?recursive=1 — Ed Donner llm_engineering — recursive public tree
[69] https://api.github.com/repos/ed-donner/agents/git/trees/main?recursive=1 — Ed Donner agents — recursive public tree
[70] https://raw.githubusercontent.com/decolua/9router/master/README.md — 9router — README (moving master snapshot)
[71] https://docs.vultr.com/how-to-use-vultr-serverless-inference-in-python — Vultr — Python inference tutorial (historical)
[72] https://platform.claude.com/docs/en/api/openai-sdk — Anthropic — OpenAI SDK compatibility
[73] https://raw.githubusercontent.com/ed-donner/llm_engineering/main/setup/SETUP-new.md — Ed Donner llm_engineering — cross-platform setup guide
[74] https://raw.githubusercontent.com/ed-donner/llm_engineering/main/week1/week1%20EXERCISE.ipynb — Ed Donner llm_engineering — Week 1 exercise notebook
[75] https://raw.githubusercontent.com/ed-donner/llm_engineering/main/week5/day1.ipynb — Ed Donner llm_engineering — Week 5 Day 1 notebook
[76] https://raw.githubusercontent.com/ed-donner/llm_engineering/main/week8/day1.ipynb — Ed Donner llm_engineering — Week 8 Day 1 notebook
[77] https://raw.githubusercontent.com/ed-donner/agents/main/1_foundations/1_lab1.ipynb — Ed Donner agents — first foundations lab notebook
[78] https://raw.githubusercontent.com/ed-donner/agents/main/6_mcp/1_lab1.ipynb — Ed Donner agents — first MCP lab notebook
[79] https://raw.githubusercontent.com/decolua/9router/master/src/app/api/v1/messages/route.js — 9router — Messages API route (moving master snapshot)
[81] https://raw.githubusercontent.com/decolua/9router/master/open-sse/translator/request/claude-to-openai.js — 9router — Claude-to-OpenAI converter (moving master snapshot)
[82] https://raw.githubusercontent.com/decolua/9router/master/tests/unit/claude-foreign-server-tool-use.test.js — 9router — foreign server-tool normalization tests (static inspection)
[83] https://api.vultrinference.com/docs/openapi.json — Vultr Inference — OpenAPI schema snapshot
[84] https://api.vultrinference.com/docs/get-started/sdks.md — Vultr Inference — SDKs and compatibility
[85] https://api.vultrinference.com/docs/concepts/limits.md — Vultr Inference — Limits
[86] https://api.vultrinference.com/docs/reference/create-message.md — Vultr Inference — Create Message reference
[87] https://api.vultrinference.com/docs/concepts/reasoning.md — Vultr Inference — Reasoning
[88] https://api.vultrinference.com/docs/workflows/claude-code.md — Vultr Inference — Claude Code on open models
[89] https://raw.githubusercontent.com/decolua/9router/971ae6389bbb9a0e19e6f099f5353cc8d30f86a6/open-sse/translator/request/openai-to-claude.js — 9router — OpenAI-to-Claude converter at 971ae6389bbb9a0e19e6f099f5353cc8d30f86a6
