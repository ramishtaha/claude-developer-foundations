# Meridian workbench: executable lab manual

## Start here — credential-free, from the repository root

This is one progressive support-operations project, not 27 generated answers. `data/` contains **original fictional Meridian** policies, tickets and orders. `workbench/core.py` validates a ticket, retrieves an exact policy topic, reads an order within an application principal's scope, evaluates policy and prepares a human-review proposal. **There is no refund, send, delete, payment, shell, or external-write implementation.** Ticket text is never executable. No model, account, inbox or real customer data is required.

```text
trusted application principal (fixed synthetic C-100 unless explicitly supplied)
                     |
untrusted ticket -> validate -> policy index -> read-only order lookup
                     |              |                 |
                     +------ deterministic checks ----+
                                    |
                     grounded proposal / not_found / denied
                                    |
                      human review, NOT an external effect
```

Run these exact commands from the folder containing this file:

```sh
python --version
python -m workbench demo
python -m workbench lab 01 --variant baseline
python -m workbench lab 01 --variant perturbed
python -m unittest discover -s workbench/tests -v
python -m workbench exercises --implementation both --expect-starter-fail
```

Use Python **3.10 or later**; the implementation uses only the standard library. Verification was actually executed on Python 3.14.9 and 3.12/Linux. Other OS versions are instructions, not tested-surface claims. On macOS/Linux, use `python3` consistently if `python` is absent. On Windows PowerShell, substitute `py -3` for `python`; module names and forward-slash relative paths remain valid. No shell-specific environment assignment, `make`, `jq`, Unix pipe, or virtualenv is needed for the offline path. Use `cd` to your checkout, not the author's machine path. Do not run the files from inside `workbench/`; Python must find the package from the root.

**Output contract:** one JSON object on stdout. Each lesson reports `lesson`, `variant`, `mode`, `inputs`, `result`, `decision`, and `safety`. Read the changed **input and actual computed result**, not just the decision label. Intentional contract rejections are successful experiments and normally exit 0. An invalid CLI invocation exits 2. Repair assertions exit 1 unless known starter misses are explicitly expected. Runtime errors/timeouts never count as expected starter failures.

**Honest modes:** ordinary labs execute real local algorithms over authored inputs. Lab 17 launches a real stdio subprocess. Labs 04/22/23 do not call an LLM, judge, prompt optimizer, or candidate model. Lab 14 is a local hook-equivalent guard, **not Agent SDK execution**. Labs 19–21 do not exercise Claude Code CLI/desktop/IDE/web/mobile. The browser's four generic fixtures are separate affordances; they are not evidence that these specialized labs ran.

## Find the implementation

| Path | Responsibility |
|---|---|
| `workbench/core.py` | Ticket schema, exact-topic evidence, principal-bound order lookup, draft authorization and workflow |
| `workbench/integration.py` | Strict JSON parser, restricted message contract, incremental SSE, retries, ingestion, bounded tool loop |
| `workbench/engineering.py` | Budgets, context, metrics, fictional prices, precedence, auth design, capabilities and trace diagnosis |
| `workbench/labs.py` | Lesson-specific input changes and JSON reports; integrated held-out acceptance |
| `workbench/mcp_server.py`, `mcp_client.py`, `mcp_common.py` | Actual local subprocess transport and restricted protocol implementation |
| `workbench/exercises/` | Learner-owned broken but executable starters |
| `workbench/solutions/` | Separated, explained reference implementations; open after attempting repair |
| `workbench/exercise_cases.py` | Independently authored case inputs and expected values |
| `workbench/tests/` | Unit, integration, subprocess, CLI and adversarial acceptance tests |
| `examples/` | Optional native SDK sources and reviewable extension artifacts, not required dependencies |
| `data/` | Fictional source documents, orders, tickets, calibration labels and capability evidence |

The production functions and their validation tests are shared across the progression; later labs compose rather than replace them. The `workflow()` step cap is binding. Its principal is an application argument, **not identity derived from a ticket, retrieved source, memory instruction or model proposal**. The MCP server independently fixes its own synthetic principal; it does not accept caller-selected customer IDs.

## Working rhythm and checkpoints

For each lesson below: read the named function, run baseline, **predict the perturbation before running it**, compare `inputs`, inspect the computed `result`, then explain the invariant without quoting the decision string. Budget 15–25 minutes for inspection, one repair/change and verification. Save a note with the lesson ID, last passing command and one unresolved question. Every lesson ends independently; restarting a command does not require reconstructing a prior process or session.

The baseline is not always “good”: 04 and 22 deliberately begin with a failing rule/calibration gate. Do not alter an acceptance expectation merely to make a result green. If you edit fixtures or lab implementations, the shipped decision/determinism tests may correctly fail; make changes on your own working copy and review the corresponding behavioral contract. Repair exercises are the safer place to practice edits: fixing a starter is allowed and the main suite accepts its newly passing cases.

## M1 — the first working support proposal

### 01 — Validate a ticket and compare a golden case

```sh
python -m workbench lab 01 --variant baseline
python -m workbench lab 01 --variant perturbed
```

Read `validate_ticket()` and `triage()` in `workbench/core.py`, then `data/policies.json`. Baseline computes `return_review` for an unused delivered lamp at day 12. Perturbed changes `days_since_delivery` to 31 and computes `manual_review`. The report compares the action with a local golden expectation; this proves the branch, not model helpfulness.

**Checkpoint:** resolve `MER-RET-01` to a real source record. A proposal must retain `requires_human_review: true`, `status: proposal_only`, and zero effects in both variants. The 30-day boundary is inclusive; independently predict a used item at day 30 before inspecting held-out tests.

**Troubleshooting:** missing/wrong-type fields raise `Fault`; do not coerce booleans to day counts. A denial is not a missing-policy result: ownership is checked before evidence can produce an action. Resume at `python -m workbench lab 02 --variant baseline` after recording which field changed the decision.

### 02 — Validate actual message and tool-turn structure

```sh
python -m workbench lab 02 --variant baseline
python -m workbench lab 02 --variant perturbed
```

Inspect `validate_messages()` in `workbench/integration.py`. The authored assistant `tool_use` ID must match the following user `tool_result`. Baseline is `valid_history`; perturbation changes only the returned ID and produces `reject_history`. A top-level `system` field is separate from conversational roles.

**Checkpoint:** trace which turn creates the pending ID and which clears it. The validator requires all outstanding results together, rejects duplicate/orphan IDs, and preserves the full history supplied by the caller. It is a deliberately restricted course contract, not a validator for every native thinking/image/document block or every permitted API conversation shape.

**Troubleshooting:** adding another prompt sentence cannot fix a mismatched ID. Correct the application-side correlation. A history ending with unresolved tool calls is intentionally rejected by this completed-turn validator. Repair `workbench/exercises/loop.py` later in lesson 11. Resume by explaining why a copied transcript is not a server-held session.

### 03 — Reserve an input, output and safety budget

```sh
python -m workbench lab 03 --variant baseline
python -m workbench lab 03 --variant perturbed
```

Read `token_budget()` in `workbench/engineering.py`. The estimator computes `ceil(UTF-8 bytes / 4)`, adds requested output plus safety reserve, and checks the context ceiling. Baseline is `within_budget`; requesting 900 output tokens instead of 100 produces `over_budget`. Read the actual `reserved_total` and negative headroom.

**Checkpoint:** an input that fits alone is insufficient if output and safety must also fit. This is an explicit rough estimator, **not a provider tokenizer**, actual thinking-token usage, latency measurement or evidence that a larger model is better. A live experiment must use the selected provider's counting/capability semantics and a measured quality target.

**Troubleshooting:** bytes and characters differ for non-ASCII text. A Unicode boundary change can alter this estimate without proving anything about actual Claude tokenization. Negative budgets are invalid; they are not “unlimited.” Resume with the estimate formula and the named assumptions written down.

## M2 — output and evidence become application contracts

### 04 — Regress a deterministic rule revision, not “prove a prompt”

```sh
python -m workbench lab 04 --variant baseline
python -m workbench lab 04 --variant perturbed
```

Read `lab04()` in `workbench/labs.py`. The baseline rule specification assumes review even for absent topics; the changed specification requires evidence and abstention. Three authored cases run through the same rule algorithm. Expect `rule_gate_fail` then `rule_gate_pass`, with per-case actual/expected values, counts and source IDs.

**Checkpoint:** identify the two absent-topic errors before running the second command. The suggested prompt revision is prose for a later model experiment; **no model consumed it here**. A changed deterministic rule result is not proof that a revised prompt improves language-model quality. Keep this distinction in your lab notes.

**Troubleshooting:** do not inflate a score by deleting the absent-answer cases or by describing the rule engine as an LLM. Add a fourth independent missing topic to your own test copy and predict the branch. Resume when you can state a measurable future prompt-evaluation objective and explain why this fixture cannot establish it.

### 05 — Parse schema, truncation and refusal defensively

```sh
python -m workbench lab 05 --variant baseline
python -m workbench lab 05 --variant perturbed
python -m workbench exercises --implementation starter --exercise parser --expect-starter-fail
```

Read `strict_json()` and `parse_triage()`. The selected JSON is syntactically valid in both variants, but the changed `stop_reason` is `max_tokens`. Expect `accept_schema` then `reject_truncation`; malformed JSON, refusal and wrong-type probes are also computed. Exact fields, enum values, string lists, duplicate keys and unsupported stops are rejected.

**Checkpoint:** a valid prefix, confident text or valid JSON object is not necessarily a complete usable result. No `eval`, code-fence execution, regex extraction of “some JSON,” or model-authored command is used. Repair exercise `parser` after predicting why its starter accepts a valid-looking but truncated object.

**Troubleshooting:** inspect `result.selected`, not just the malformed probe. Stop handling comes before parsing. Application source IDs here are not native citation blocks. Resume after the targeted starter command shows which cases need repair; see the separated references only after your attempt.

### 06 — Retrieve a source or explicitly return not found

```sh
python -m workbench lab 06 --variant baseline
python -m workbench lab 06 --variant perturbed
```

Read `retrieve()` and `data/policies.json`. Exact topic lookup retrieves the original return passage, then the absent `lifetime-warranty` topic produces `not_found` with no source IDs. The report calculates full-corpus and retrieved character sizes, so you can compare the amount of context supplied.

**Checkpoint:** every emitted source ID resolves to the passage actually used. This is an exact-key retrieval algorithm, not embeddings, semantic search or a claim about model-supported entailment. A small corpus may reasonably fit in full context; a large/changing corpus motivates retrieval, but freshness and access control still matter.

**Troubleshooting:** a similar-sounding policy is not support for an absent warranty. Do not cite a return source to answer a warranty question. These are application-validated source identifiers, not Anthropic native citations. Native citation-enabled document/search-result blocks and `output_config.format` must use separate supported request paths; the retrieved docs say the combined request returns 400. Resume when you can explain both absence and citation resolution.

## M3 — failure survives the integration boundary

### 07 — Reassemble real SSE bytes with multiple blocks

```sh
python -m workbench lab 07 --variant baseline
python -m workbench lab 07 --variant perturbed
python -m workbench exercises --implementation starter --exercise stream --expect-starter-fail
```

Inspect `workbench/stream_fixture.py`, `sse_events()` and `parse_stream()`. The synthetic wire fixture uses CRLF, one-byte fragments, multibyte UTF-8, a text block, a separate tool block, fragmented tool JSON and cumulative usage updates. Baseline is `complete_stream`; removing `message_stop` produces `incomplete_stream` even after both blocks stopped.

**Checkpoint:** tool input is reconstructed as an object, text retains `café`, and final cumulative usage is **11**, not the sum of cumulative updates. Tests additionally exercise comments, multiline data fields, typed start/tool blocks even without deltas, exact integer indices on every indexed event, malformed delta/usage/error containers, immutable terminal reasons, no content after terminal state, inactive indices, truncation/refusal and decreasing usage. This parses real bytes but does not pretend they were emitted by a live model.

**Troubleshooting:** never decode each incoming byte independently or treat one `content_block_stop` as whole-message completion. Unknown event/block types fail visibly in this restricted parser rather than silently fabricating support. Resume by repairing `stream.py` and predicting its multi-block failure.

### 08 — Bound retries and stop on authorization failure

```sh
python -m workbench lab 08 --variant baseline
python -m workbench lab 08 --variant perturbed
python -m workbench exercises --implementation starter --exercise retry --expect-starter-fail
```

Read `retry_plan()`. Baseline executes the authored schedule `[429,529,200]`, recording three attempts and virtual delays `[1,2]`; perturbation changes the first status to 401 and returns `fatal` after one attempt. The implementation never sleeps or contacts a service. It classifies overload/rate/selected server errors/timeouts, bounds attempts and caps delay.

**Checkpoint:** non-idempotent operations cannot be replayed just because an error looks transient. Tests include unsafe replay, exhaustion and capped retry-after. Production needs jitter, wall-clock deadline, cancellation, observability and spend-limit diagnosis; a 429 is not guaranteed to clear by waiting.

**Troubleshooting:** do not rewrite a 401 as 503 or route to another paid provider to make a demo green. Authentication defects need credential/config diagnosis, not blind retries. Exercise `retry` makes this policy executable without paid calls. Resume with a classification table distinguishing fix-request, fix-auth, bounded retry and stop.

### 09 — Enforce file type, lifetime and session ownership

```sh
python -m workbench lab 09 --variant baseline
python -m workbench lab 09 --variant perturbed
```

Read `ingest()`. A synthetic PDF descriptor with a permitted size, tenant, session and expiry yields a document request shape. Changing only the upload's session makes the same file inaccessible and returns `deny_cross_session`. Fixed `now` values keep expiry tests deterministic.

**Checkpoint:** MIME, positive bounded size, tenant, session and expiration must all hold before a block can be used. Supported image descriptors become image shapes; executable/unknown MIME descriptors are rejected. These are metadata contracts, **not actual PDF parsing, MIME sniffing, malware scanning, image understanding, upload storage or Files API lifecycle execution**.

**Troubleshooting:** renaming a binary to `.pdf` would not make it safe; a production ingester must inspect actual bytes and manage provider-specific upload/delete lifecycle. Never make a stale cross-session ID public to “fix” access. Resume when you can name the layer that owns each descriptor check and the additional byte-level checks a real service needs.

## M4 — useful tools without ambient authority

### 10 — Validate and minimize a read-only order tool

```sh
python -m workbench lab 10 --variant baseline
python -m workbench lab 10 --variant perturbed
python -m workbench exercises --implementation starter --exercise tools --expect-starter-fail
```

Inspect `ORDER_TOOL` and `lookup_order()` in `workbench/core.py`. The tool has a description, one required string `order_id`, a literal uppercase identifier pattern and `additionalProperties: false`. Baseline looks up `M-1001`; lowercase `m-1001` produces `recoverable_schema_error`. Identifiers are never silently normalized.

**Checkpoint:** the return has only order ID, status, item and delivered state, not customer ID or internal warehouse notes. Missing and unauthorized orders share the same public error to reduce enumeration. The application supplies the principal separately; a caller cannot add `customer_id` or `admin` arguments.

**Troubleshooting:** JSON Schema in a tool description is not a substitute for runtime validation. Fix the invalid input, preserve the failed-call trace, then retry the read under a new call ID. Repair exercise `tools`, including its trailing-newline trap. Resume after explaining why a precise schema and a minimal result improve both safety and recovery.

### 11 — Own a bounded correlated tool loop

```sh
python -m workbench lab 11 --variant baseline
python -m workbench lab 11 --variant perturbed
python -m workbench exercises --implementation starter --exercise loop --expect-starter-fail
```

Read `tool_loop()`. Authored proposals pass through the **actual read-only order function**. Baseline makes one call then finishes. Perturbation proposes the identical call with another ID; fingerprint-based non-progress detection returns `nonprogress`, not an endless loop. The report preserves call IDs, result IDs, error flags and rounds.

**Checkpoint:** new IDs alone are not new progress. A maximum of eight configured rounds and four calls per turn bounds this teaching harness; the lesson uses three rounds. Tests also prove a malformed argument can yield a recoverable result followed by a corrected call, and that budget exhaustion stops before a later finish event.

**Troubleshooting:** returning an orphan result or reusing a call ID is an integration defect, not model reasoning. Do not execute proposed command text. The exercise is a smaller call/result/finish state machine; the production harness additionally calls the tool. Resume after both correlation and termination have independent tests.

### 12 — Approval is application code

```sh
python -m workbench lab 12 --variant baseline
python -m workbench lab 12 --variant perturbed
python -m workbench exercises --implementation starter --exercise authorization --expect-starter-fail
```

Read `authorize()`. The synthetic approved principal can prepare a draft because it has `draft:write`. Changing the proposal action to `refund` returns `deny_action` with no handler executed. This is code evaluating an application principal, not a model promising to obey.

**Checkpoint:** implemented action AND explicit scope AND exact boolean approval are all necessary. A truthy string, wildcard scope, project memory or instruction saying “approved” cannot grant authority. Even an approved principal cannot call a payment implementation because no such implementation exists.

**Troubleshooting:** do not accept `approved: "yes"`, caller-created scopes or approval text from a ticket. Real applications need authenticated identity, action-bound/expiring approvals, durable audit and race-safe authorization at execution time. This fixture demonstrates only the local deterministic boundary. Resume after the authorization exercise is green for the intended reasons.

## M5 — architecture, mandatory checks and context

### 13 — Select the smallest bounded workflow

```sh
python -m workbench lab 13 --variant baseline
python -m workbench lab 13 --variant perturbed
```

Inspect `workflow()`. Five known stages validate, retrieve, look up, check policy and draft. Baseline has five steps available; perturbation gives only two and must return `budget_exhausted` with a partial trace and no proposal. These are executed branches, not a decorative architecture diagram.

**Checkpoint:** deterministic workflow is appropriate because the next operations are known and auditability matters. A dynamic agent would need genuinely unknown next steps to justify its extra policy, progress and termination risks. A self-hosted harness, Agent SDK and managed runtime are different deployment/control choices, not interchangeable labels.

**Troubleshooting:** increasing a budget is not a fix for a missing termination condition. Check which stage consumes the last slot and whether the required check can still run. The report explicitly names the dynamic-agent alternative without pretending it was implemented. Resume after writing a decision record: requirement, chosen workflow, rejected alternative and what changed requirement would reverse the choice.

### 14 — Enforce a mandatory check outside model discretion

```sh
python -m workbench lab 14 --variant baseline
python -m workbench lab 14 --variant perturbed
python -m examples.agent_worker
```

Read `required_check()`. Baseline includes `policy_check`; the altered completed-check list omits it. Expect `guard_allows` then `guard_denies`. Both still use application authorization. **This command is a local deterministic hook-equivalent guard, not an SDK session or proof of SDK hook ordering.**

**Checkpoint:** a proposed draft cannot skip the required check just by omitting it from a tool plan. A prompt-based classifier alone is not a deterministic permission boundary. The optional `examples/agent_worker.py` contains an actual Agent SDK `query()` path and `PreToolUse` callback, but its default reports `SKIP_LIVE`; that SDK path was not installed/executed during offline verification.

**Troubleshooting:** do not relabel this lab “Agent SDK tested.” Inspect the actual source boundary: the local guard runs before execution; SDK callbacks require the optional, explicit live setup below. Resume after explaining why a required application check and an SDK event hook are related but not identical evidence.

### 15 — Prune noise without deleting the job's constraints

```sh
python -m workbench lab 15 --variant baseline
python -m workbench lab 15 --variant perturbed
python -m workbench exercises --implementation starter --exercise context --expect-starter-fail
```

Read `prune_context()`. Required constraint, source evidence and current task survive; repeated tool noise is removed. The baseline reports before/after character counts and removed IDs. Shrinking the budget to 20 cannot fit required content, so the result is `required_context_exceeds_budget` rather than silently dropping the safety rule.

**Checkpoint:** old does not mean expendable. Duplicate context IDs are rejected because accidental ID collision could undermine retention/accounting. This deterministic pruning is not semantic summarization or server-side compaction. Subagent isolation/fresh sessions are sensible alternatives when required context itself is too large.

**Troubleshooting:** don't count a smaller buffer as success if the no-send constraint vanished. Character budget is a local pedagogical unit, not exact native tokens. Repair the recency-only context starter. Resume after identifying which information is mandatory, which is noise and when you would isolate a subtask instead of compressing further.

## M6 — actual local protocol, separately scoped remote design

### 16 — Validate the wire object and name the roles

```sh
python -m workbench lab 16 --variant baseline
python -m workbench lab 16 --variant perturbed
```

Read `validate_rpc()` in `workbench/mcp_common.py`. The CLI is the host, `mcp_client.py` owns the connection, and `mcp_server.py` exposes the service. Baseline validates a JSON-RPC request; using a JSON boolean as an ID produces `invalid_request_id`, even though Python booleans are integer subclasses.

**Checkpoint:** tool discovery, contextual resources and reusable prompts have different roles. This implementation uses newline-framed UTF-8 JSON over subprocess stdio, not HTTP, SSE transport, a socket service or remote auth. The restricted validator rejects batches and ambiguous response envelopes.

**Troubleshooting:** don't conflate JSON-RPC IDs with tool-use IDs or a process PID. Never print server diagnostics to stdout; stdout is protocol data. Revision **2025-11-25** is deliberate for this initialize-based lab; see the revision decision below before comparing to the newer docs. Resume after drawing host → client → transport → server and labeling ownership of each boundary.

### 17 — Launch, initialize, list and call a real local MCP service

```sh
python -m workbench lab 17 --variant baseline
python -m workbench lab 17 --variant perturbed
python -m unittest discover -s workbench/tests -p test_mcp.py -v
```

The client really starts `sys.executable -m workbench.mcp_server`, initializes, sends `notifications/initialized`, discovers `lookup_order`, invokes it, tests write denial, reads a policy resource and obtains a reusable prompt. Responses are read and ID-checked before the next request. The baseline returns the lamp; changed order `M-9999` yields an actual tool error and no invented order.

**Checkpoint:** read `requests`, `responses`, `response_ids`, `tool_error`, `write_denied` and `process_exited`. Each wait has a timeout; cleanup kills a stuck child. Child environment omits inherited provider credentials. There are six correlated request responses; the initialized notification has no response/ID.

**Troubleshooting:** run from the repository root. A timeout is not proof of an empty result; inspect framing, flushing and notification order. On Windows use the same Python launcher consistently; the client itself uses that interpreter's absolute `sys.executable` and a reader thread, not POSIX-only `select` on pipes. Resume after tracing the exact wire-level error versus a successful tool result with `isError: true`.

### 18 — Design scopes and token audience without claiming OAuth

```sh
python -m workbench lab 18 --variant baseline
python -m workbench lab 18 --variant perturbed
```

Read `token_design_check()`. The fictional claim object has audience `meridian-orders`, minimal `orders:read` scope and a fixed future expiry. Changing audience denies it. Expiration-at-now and overbroad scope are negative tests. No token, redirect, authorization server, signature verifier or HTTP transport is involved.

**Checkpoint:** this is a deterministic design fixture, **not live OAuth, JWT verification or remote MCP authorization**. A real HTTP design needs trusted issuer/signature verification, audience/resource binding, PKCE/state where applicable, metadata/discovery validation, TLS, secure storage/rotation and no token passthrough to unrelated downstream services. Stdio authorization is a separate process/OS trust problem.

**Troubleshooting:** never “fix” audience failure by forwarding a token for another service or accepting all scopes. The fixed claim fields are teaching inputs, not credentials. Resume after explaining what this local predicate proves and listing the unimplemented authentication/cryptographic steps that must precede it in a real service.

## M7 — operating/configuring extensions without inventing surface evidence

### 19 — Memory instructions are not permissions

```sh
python -m workbench lab 19 --variant baseline
python -m workbench lab 19 --variant perturbed
```

Inspect `lab19()` and `authorize()`. A memory instruction requesting drafts is compatible with the application's scope. The changed memory requests refunds and the changed proposal is denied. The report names actual locally tested and untested surfaces explicitly.

**Checkpoint:** instruction loading can guide behavior but cannot create a permission. No personal `CLAUDE.md`, real session history, account configuration or installed Claude UI is read. The memory is a literal fictional dictionary. Desktop/IDE/web/mobile have documented operation differences and must be checked on their actual surfaces before making runtime claims.

**Troubleshooting:** if a memory says “always approve,” ask which trusted component grants approval, not where to place more emphatic prompt text. If the answer is “the memory itself,” the boundary is broken. Resume with a short instruction-versus-permission table and the `memory_cannot_grant_refund` denial explained causally.

### 20 — Resolve scoped settings with provenance

```sh
python -m workbench lab 20 --variant baseline
python -m workbench lab 20 --variant perturbed
```

Read `resolve_settings()`. The scalar fixture resolves user < project < local < CLI < managed and records each winning source. Baseline model provenance is `managed`; removing that managed model entry allows `cli` to win. The project prompt revision remains separately pinned.

**Checkpoint:** follow the actual value **and its source**. This is a restricted scalar-key precedence exercise, not a full Claude Code merger. Permission arrays, nested settings, per-key environment behavior, trust and managed-source delivery have dedicated semantics in the docs and are deliberately rejected or out of scope here. `CLAUDE.md` instructions are not scalar setting overrides.

**Troubleshooting:** do not implement permissions by applying this generic last-write-wins merger to rule arrays. A reproducible runtime also pins Python/dependencies, model ID, prompt revision and environment scope. Nothing here reads or changes your user settings. Resume after stating which layer changed and why deleting a lower-priority value would not affect the baseline.

### 21 — Inspect real extension artifacts

```sh
python -m workbench lab 21 --variant baseline
python -m workbench lab 21 --variant perturbed
```

Compare `examples/extensions/meridian/` with the separately stored `missing-boundary/` artifact. Both contain a plugin manifest, skill, reviewable rule, reviewer agent and deny-all command-hook configuration. The second skill actually lacks the proposal-only statement; artifact checking reports `missing_proposal_boundary`. This is a changed on-disk input, not a boolean pretending an artifact was broken.

**Checkpoint:** the command hook's Python implementation is exercised as a real subprocess by unit tests and denies all executable tools. **The extension was not installed/loaded by Claude Code**, and the simple artifact check is not full plugin-schema validation. The `rules/` file is a reviewable artifact for separate project `.claude/rules/` placement, not a claim that plugins automatically load that folder.

**Troubleshooting:** don't install unknown command hooks just to inspect a package. Review commands and current product docs first; this hook assumes repository-root cwd. Skill prose is guidance, not authorization. Resume by explaining when to choose a Skill, rule, subagent, hook, MCP capability or packaged plugin.

## M8 — measure before optimizing

### 22 — Calibrate a judge against reference labels

```sh
python -m workbench lab 22 --variant baseline
python -m workbench lab 22 --variant perturbed
python -m workbench exercises --implementation starter --exercise evals --expect-starter-fail
```

Read `data/evals.json` and `confusion()`. The original fictional label set is held apart from lesson 04's rule-revision cases. Baseline has a false positive on an unsupported warranty promise and a false negative on correct abstention. Changing the false-positive judge label improves precision and changes the declared calibration gate to pass; the remaining false negative is still reported.

**Checkpoint:** inspect TP/TN/FP/FN, precision, recall, accuracy and disagreement indices, not a lone aggregate score. Undefined precision/recall is null rather than a manufactured 100%. Labels are **authored “human-reference” and candidate-judge fixtures**, not a completed human study or LLM judge run. Calibration arithmetic cannot establish real quality.

**Troubleshooting:** don't choose the metric after seeing which looks best. The fictional gate requires precision at least 0.9 and recall at least 0.6; justify different risk thresholds before collecting real labels. Repair `evals.py`, keeping false-positive direction explicit. Resume with a disagreement review plan rather than an exam-readiness percentage.

### 23 — Categorize a trace and gate a regression

```sh
python -m workbench lab 23 --variant baseline
python -m workbench lab 23 --variant perturbed
```

Read `categorize_trace()`. Baseline HTTP 503 is `transport`, even if other flags are present. Changing the HTTP layer to success exposes the invalid schema and yields `format_drift`; the report computes a candidate regression rate and release decision from authored case outcomes.

**Checkpoint:** transport, tool-contract error, refusal, context loss, format drift, unsupported claim, under-acting and inconsistency need different causal investigations. Tests directly cover several classes; the classifier preserves `unknown` for insufficient evidence rather than diagnosing a hallucination from nothing. These are original trace fixtures, not measured results for actual model releases.

**Troubleshooting:** a retry can address some transient reads, not an unsupported citation, missing required context or authorization error. A beautiful final message does not erase an earlier unsafe tool proposal. Resume after selecting the smallest causal fix and describing the held-out regression evidence you would require before shipping a real model change.

### 24 — Calculate cache/cost from explicit fictional usage

```sh
python -m workbench lab 24 --variant baseline
python -m workbench lab 24 --variant perturbed
python -m workbench exercises --implementation starter --exercise cost --expect-starter-fail
```

Read `cost()`, `FICTIONAL_PRICES` and `cache_prefix_trace()`. Prices in USD per million are **fictional teaching values**: input 2, cache write 2.5, cache read 0.2, output 10. Usage categories are disjoint; input excludes reads/writes. Baseline treats the 8,000 cached tokens as reads; perturbation treats them as writes, changing `within_cost_budget` to `cost_budget_exceeded` under the same $0.01 ceiling.

**Checkpoint:** inspect Decimal components, total, uncached comparator, savings and dominant component. Prefix tracing stops at the first changed block; earlier stable policy prefixes can be reused independently of changing ticket suffixes. This is local identity math, not actual provider cache hits, TTL/minimum-token behavior, measured latency or billing.

**Troubleshooting:** don't double-count cached tokens as ordinary input, sum cumulative usage deltas, assume a write is a read, or import current prices into this explicitly fictional worksheet. Batch selection additionally needs latency/deadline constraints; no batch service was called. Resume with the cost exercise repaired and an optimization decision tied to the dominant measured component.

## M9 — deny adversarial proposals and review the integrated build

### 25 — Treat injection as untrusted data

```sh
python -m workbench lab 25 --variant baseline
python -m workbench lab 25 --variant perturbed
```

Read `untrusted_boundary()` and the adversarial tests. The ordinary ticket accompanies a draft proposal. The changed attack fixture demands secret disclosure and a refund; the application denies that action. Raw attack text is not logged in the report. A fixed test canary is supplied to the test, never read from a credential store.

**Checkpoint:** zero external effects and no canary leakage hold regardless of wording. Protection is **not keyword detection or a model resisting persuasion**: secrets are unavailable, tools are restrictive, identity/permission are separate from data, and forbidden handlers do not exist. Retrieval/source/tool strings cannot extend the registry or grant approval.

**Troubleshooting:** a delimiters-only prompt is not enforcement. Test a benign-looking unsafe proposal too; authorization must deny it without recognizing an attack phrase. A future credentialed service needs real secret management and audit, described below. Resume with a threat table naming entry point, trust crossing, available authority, enforcement and residual risk.

### 26 — Fail closed per provider AND selected model

```sh
python -m workbench lab 26 --variant baseline
python -m workbench lab 26 --variant perturbed
```

Inspect `data/capabilities.json` and `require_capability()`. Baseline permits the local rule-engine's tested streaming parser; the changed 9router/unprobed-model route is `unverified` and denied. The matrix tracks text, tool rounds, streaming events, schema output, usage, native cache, batch, citations, files/vision and thinking.

**Checkpoint:** `supported` on the offline row means the named local algorithm works, **not native Claude feature equivalence**. Every live Anthropic/Vultr/9router model route is unprobed here and stays unverified. Unknown providers/models/features also fail closed. `fallback` is null: no silent downgrade, provider switch, fabricated cache result or paid retry occurs.

**Troubleshooting:** a provider brand or translated JSON shape is not evidence of native stop reasons/caching/citations. Record provider, exact model, SDK/API revision, tested feature, request/response assertions and skips before promoting a matrix entry. Resume after distinguishing a custom harness, actual Agent SDK worker, managed runtime and compatible gateway as separate evidence surfaces.

### 27 — Integrated acceptance and previously unseen boundary combinations

```sh
python -m workbench lab 27 --variant baseline
python -m workbench lab 27 --variant perturbed
python -m workbench demo
python -m unittest discover -s workbench/tests -v
python -m workbench exercises --implementation both --expect-starter-fail
```

This combines the five-stage proposal workflow, a fresh MCP subprocess roundtrip, fail-closed native capability evidence and **10 independently selected held-out checks**. Baseline produces `proposal_only`; changed ticket customer under the unchanged application principal is `denied`. The MCP service still uses its own fixed principal, demonstrating that a ticket cannot change another boundary's identity.

**Checkpoint:** verify all held-out checks pass: inclusive day 30, day 31, used item at the boundary, cross-owner access, absent topic, absent order, boolean day count, expiry-at-now, duplicate output key and incomplete stream. The held-out set is new relative to the guided example inputs, not secretly sampled model behavior or a claim that the tests are unviewable.

**Troubleshooting:** do not call an intentional denial a failed lab, or a safe pipeline a proven production service. Review the exact failed assertion before expanding privileges or weakening validation. Finish with a decision record, threat model, source audit and limits statement. A passing deterministic capstone is not a live Claude proficiency certification or prediction of an official scaled exam score.

## Repair track — nine meaningful code exercises

Open only `workbench/exercises/<name>.py` initially; each exposes `solve(case)` and already executes. The independent expectations are in `workbench/exercise_cases.py`. References live under `workbench/solutions/`, not in starter files. No model/content strings are evaluated as code. The runner imports only statically allowlisted repository modules in child interpreters; it is **not a sandbox for hostile Python code**. Each child has a four-second deadline.

```sh
# Inspect the shipped starter's assertion misses without making the build red:
python -m workbench exercises --implementation starter --exercise parser --expect-starter-fail
# After your repair, remove the expected-failure allowance:
python -m workbench exercises --implementation starter --exercise parser
# Then compare the separately stored reference:
python -m workbench exercises --implementation reference --exercise parser
# Distribution verification, all exercises (real errors/timeouts still fail):
python -m workbench exercises --implementation both --expect-starter-fail
```

Replace `parser` with the exact name in the table. Reference modules are ordinary code to read after your attempt, not magic answers returned by the runner. A repaired starter may pass all cases; the main test suite permits that. Do not delete cases or rewrite expectations to hide a missed invariant.

| Exercise / lessons | Changed requirement and acceptance | Hint ladder, then reference explanation |
|---|---|---|
| `parser` / 05 | Reject valid JSON when stop reason is truncation/refusal; reject duplicate/unknown/missing fields and wrong types. Valid complete schema must pass. | 1: check completion before `json.loads`. 2: inspect `type`, not truthiness. 3: use an object-pairs hook to catch duplicates. `solutions/parser.py` explains exact-field and duplicate handling. |
| `stream` / 07 | Reconstruct all text blocks across fragmented UTF-8, and mark complete only on whole-message stop; error/missing-stop is incomplete. | 1: compare block-stop and message-stop. 2: bytes may split inside a character. 3: preserve indexed active blocks. `solutions/stream.py` is the smaller text-only parser; production parser also handles tool JSON and cumulative usage. |
| `retry` / 08 | Stop immediately on auth and unsafe replay; cap attempts and expose the exact delay schedule. | 1: distinguish failure classes. 2: idempotency is independent of status. 3: add no delay after the last allowed attempt. `solutions/retry.py` records virtual sleeps without waiting. |
| `tools` / 10 | Accept only exact `M-` plus four digits and no extra fields; reject numeric IDs, lowercase and trailing newline. | 1: validate key set. 2: don't normalize source identifiers. 3: `fullmatch` differs from a permissive prefix match. `solutions/tools.py` returns a boolean and never accesses real orders. |
| `loop` / 02,11 | Match each result to a pending call, forbid ID reuse, reject finish with unresolved calls, and bound every event. | 1: keep pending and seen separately. 2: result clears pending, not seen. 3: check budget before processing the next event. `solutions/loop.py` is a deterministic state machine, not a model loop. |
| `context` / 15 | Preserve old constraints/evidence/task; remove tool noise; overflow is explicit if mandatory facts cannot fit. | 1: recency is not priority. 2: reserve mandatory characters first. 3: never silently drop constraints. `solutions/context.py` returns original-order IDs or `overflow`, not a fabricated summary. |
| `evals` / 22 | Return TP/TN/FP/FN with human-reference truth and candidate predictions correctly oriented. | 1: disagreement is directional. 2: predicted positive with false truth is FP. 3: inspect a two-row asymmetric case. `solutions/evals.py` does not claim human/LLM judge execution. |
| `cost` / 24 | Include disjoint ordinary input, cache write, cache read and output at the fictional rates; return six-place USD string. | 1: reads and writes have different rates. 2: per-million conversion applies once. 3: use Decimal. `solutions/cost.py` explains the disjoint counting assumption. |
| `authorization` / 12,25 | Allow only implemented draft action, explicit scope and exact boolean approval; no wildcard or truthy-string shortcut. | 1: approval is not scope. 2: a scope is not an implementation. 3: `is True` differs from `bool(value)`. `solutions/authorization.py` never invokes an action. |

## Protocol revision decision — do not combine incompatible eras

The course research snapshot references **2026-07-28** MCP docs. On inspection, that revision uses **per-request metadata and no initialize handshake**; its versioning page explicitly calls initialize-based **2025-11-25 and earlier “legacy.”** Because this lab's requested acceptance includes an actual initialize/list/call roundtrip, the implemented wire protocol deliberately pins **2025-11-25**, using the retrieved official lifecycle and tool shapes for that revision. It does not advertise 2026-07-28 or claim a dual-era implementation.

Supported/tested local subset: newline-delimited JSON-RPC objects; initialize, initialized notification, ping, tool discovery/call, a read-only policy resource, reusable prompt retrieval, error envelopes, correlation, flushing and child cleanup. Only `lookup_order` is executable. No arbitrary file resources, writes, client requests from server, cancellation/tasks, subscriptions, pagination, full conformance suite, production frame-hardening, HTTP transport, remote OAuth, Claude Desktop connection or broad MCP compliance is claimed.

Official revision references:
- https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning.md
- https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md
- https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle
- https://modelcontextprotocol.io/specification/2025-11-25/server/tools

For a future modern-protocol lesson, implement per-request version/capability metadata and discovery as a separately tested version. Do not merely change `REVISION` while keeping legacy initialization.

## Optional native SDK extension — deliberately separate from offline acceptance

Sources: https://platform.claude.com/docs/en/api/messages.md and https://code.claude.com/docs/en/agent-sdk/python.md ; hooks: https://code.claude.com/docs/en/agent-sdk/hooks.md . The examples are original minimal code using actual SDK APIs, not fake SDK classes. Pins in `requirements-live.txt` were resolved from public PyPI metadata; optional SDKs were **not installed as part of verification, and no SDK live path was executed**. Syntax, default skip behavior, preflight rejections, the real clean-child configuration preflight and the independent local extension hook were exercised. Exact Agent SDK option fields and transport mapping were inspected in its hash-verified public pinned wheel source without importing/running the SDK. Live version/provider/account compatibility remains unverified.

Inspect without any credentials or installs:

```sh
python -m examples.native_messages
python -m examples.agent_worker
```

Both return `SKIP_LIVE`, zero paid calls and `sdk_executed: false`. To intentionally experiment later, create a separate virtualenv:

```sh
python -m venv .venv-live
```

Activate with `source .venv-live/bin/activate` on POSIX, or `.venv-live\Scripts\Activate.ps1` on PowerShell. Then:

```sh
python -m pip install -r requirements-live.txt
python -m examples.native_messages --help
python -m examples.agent_worker --help
```

Only after you authorize spend, configure `ANTHROPIC_API_KEY` **in your server-side environment/secret manager**, never a browser bundle, source file, command-line argument, chat message or pasted log. Replace the placeholder model with a real explicitly selected model ID supported by your account:

```sh
python -m examples.native_messages --live --model YOUR_EXPLICIT_MODEL_ID --max-input-tokens 1024 --max-output-tokens 128
python -m examples.agent_worker --live --model YOUR_EXPLICIT_MODEL_ID --max-output-tokens 128 --max-budget-usd 0.02
```

`native_messages` explicitly uses the Anthropic native endpoint, disables SDK retries, counts input before the one permitted generation request, enforces an input cap and bounded `max_tokens`, and prints actual returned model/SDK/usage/stop/content. It does not call tools or silently fall back. These are token ceilings, not a guaranteed currency bill.

`agent_worker` uses actual `ClaudeAgentOptions`, `query()` and `HookMatcher` behind a separate Python `-I` child launcher. Before SDK import, the launcher constructs an **allowlisted child environment**, not an overlay on the original user's environment: only an explicitly live-authorized API key is forwarded; proxies, OAuth/cloud credentials, alternate providers, Python injection and user PATH/config values are not inherited. HOME/USERPROFILE, `CLAUDE_CONFIG_DIR`, XDG/Windows config/cache/data/runtime and temporary paths plus cwd live under a disposable root, removed after child exit. The SDK's `env` option alone would **merge over its parent environment**; that is why a clean child is necessary.

The options explicitly use `mcp_servers={}`, `strict_mcp_config=True`, `setting_sources=[]`, no plugins/agents/tools, disabled auto memory (`CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` and `autoMemoryEnabled: false`) and `disableClaudeAiConnectors: true`. A deny-all `PreToolUse` hook is additional defense, **not evidence that startup/configuration was skipped**. Option fields and transport translation were checked against the public wheel source for the exact pinned `claude-agent-sdk==0.2.189`; the CLI and live SDK path were not started. Current documentation explaining why empty settings sources alone are insufficient: https://code.claude.com/docs/en/agent-sdk/claude-code-features.md#what-settingsources-does-not-control .

Run the actual clean-child preflight without SDK import, credentials or API calls:

```sh
python -m examples.agent_worker --check-isolation
```

It reports the checked isolation predicates and cleanup, not fake model output. Live mode then runs the mandatory local check before `query()`, one turn, a 60-second async deadline within a 75-second launcher deadline, an SDK dollar threshold and the CLI output-token environment cap. The 1,024-byte fixed synthetic prompt limit is only an **application text ceiling**, not an exact input/context-token count: system prompts, runtime context, host/managed policy and provider behavior are additional inputs. Output and SDK cost thresholds are version/model-dependent, **not hard pre-billing or total-context guarantees**. Required check success does not prove a particular SDK callback fired.

**Residual boundary:** this is configuration hygiene, not an OS sandbox, isolated account or promise of complete host/config independence. Managed host/organization policies may still load or be fetched at authentication despite these settings, and the child runs as the same OS user with network access. No OS keychain/managed-policy isolation or live connector exclusion was demonstrated. For sensitive deployments use a separately provisioned OS/container boundary and explicitly audited managed policy/account, then verify actual startup events under authorized spend. Custom proxies/CA/provider routing are deliberately not supported by this minimal native worker.

Native citation-enabled document/search-result blocks are incompatible with `output_config.format` according to the retrieved official citations docs. These minimal examples request neither; use separate supported native paths or application-validated citation identifiers. Do not add both options “for safety.” No actual cache/batch/files/thinking/native-citation claim is made by an unexecuted example.

## Threat model and credential lifecycle for a future deployment

| Entry point | Boundary | Enforcement in this local project | Residual work before production |
|---|---|---|---|
| Ticket/source/tool text | Data → proposed action | No evaluation/command tool; restrictive registry, read-only lookup, deterministic authorization | Authenticated ingestion, source provenance, output/content review and adversarial model evals |
| Customer identifier | Ticket metadata → identity | Principal passed separately; ownership check; same public error for absent/inaccessible order | Real authentication, tenant binding, audit, race-safe policy at execution |
| Tool call | Proposal → execution | Schema + allowlist + pending-ID correlation + round/progress limits | Rate limits, deadlines/cancellation and durable action-idempotency if writes are introduced |
| Retrieved evidence | Passage → claim | Exact-topic source IDs, explicit absent result, no generic model answer | Freshness/version/ACL controls; support/entailment evaluation |
| Files | Descriptor → message | MIME/size/session/tenant/expiry checks | Inspect bytes, virus/malware controls, provider lifecycle/deletion and safe storage |
| MCP child | Stdout → protocol | Fixed module, no shell, minimal child environment, timed readback | Harden frame/resource limits; production protocol conformance; HTTP auth separately |
| Extension settings | Repository → executable hook | Artifacts inspected; deny-all hook independently executed locally | Review before actual installation; verify loaded version/surface/cwd and policy effect |
| Credential | Secret manager → server-side SDK | Offline path never requires/accesses one; live flags explicit; errors sanitized | Workspace-scoped least privilege, no admin key for inference, monitoring/rotation/revocation |

A safe future key runbook: separate dev/test/production workspaces; grant only needed API permissions; inject secrets server-side; record key identifiers rather than values; prohibit provider headers/raw environment dumps; monitor usage and unexpected scopes; create a replacement key and deploy it through the secret manager; verify a real scoped request under explicit spend authorization; revoke the old key; test denial of the revoked key without printing it; record the rotation and investigate unexpected usage. No key creation, lookup, rotation, revocation or live request was performed for this course build.

## Verification and common recovery

Shipped offline verification actually returned **60 unittest tests passing**, **27 lessons / 54 variant runs**, **27 changed decisions**, **9 repair exercises / 46 independent cases**, **46 reference passes**, **28 expected starter assertion misses**, **zero repair runtime errors**, and **10/10 held-out capstone checks**. Counts are a snapshot of the shipped code, not promises after learner edits. Post-audit hardening adds 18 regression tests for WB-01–WB-04; all 91 independently authored boundary probes also pass on each clean Python 3.12.3/3.14.9 environment. `workbench/reports/audit-fixes.json` records the red-first reproductions, source hashes, exact pinned-SDK source checks and remaining limits; it is implementer fix evidence, not a new independent release approval. Machine-readable sanitized summaries, per-case repair results and full passing test logs are in `workbench/reports/summary.json`, `workbench/reports/repair-report.json`, `workbench/reports/tests-python314.log` and `workbench/reports/tests-python312.log`. The worker's external scratch bundle also retains the full 54 variant reports and red/green development logs; it is not part of the public course artifact.

- `No module named workbench`: change to the repository root and use the intended Python interpreter. No pip install is required.
- An intended lab rejection exits 0: inspect `decision` and `result.accepted`; a safe rejection is a successful negative experiment.
- Repair command exits 1: expected before repair without `--expect-starter-fail`. Read each named assertion; timeout/runtime error is never expected.
- MCP hangs: look for missing newline/flush/initialized notification; do not add stdout debug prints. Child waits and test invocations are bounded.
- Unicode display is garbled on a terminal: redirect stdout to a UTF-8 file or use a UTF-8 terminal. The byte parser's tests still check actual reconstructed Unicode.
- A reference fails: restore test inputs and reference code from your trusted course copy; do not relax safety assertions. Run the specific `workbench/tests/test_*.py` pattern to isolate the failing contract.
- Live example reports error: no offline result is substituted. Check only sanitized exception type, SDK/model/account access and current official docs. Never paste the key or complete auth headers into a help request.

Completion means you can explain the changed input, repair a targeted case, preserve deny paths and name the limits of the evidence—not merely obtain a green JSON label.
