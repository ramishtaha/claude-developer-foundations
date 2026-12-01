# Independent workbench audit

## Outcome and scope

**The documented offline acceptance results reproduce on Python 3.12.3 and 3.14.9. Two medium and two low findings remain.** No critical/high issue, executable injection path, live credential, paid call, or external write implementation was found in the reviewed workbench. This is not an unconditional release approval: malformed-stream handling and the optional Agent SDK isolation assumptions need attention.

Reviewed the real capstone, all 27 specialized labs in both variants, nine repair exercises and their references, local MCP client/server, optional SDK sources, `LABS.md`, and `requirements-live.txt`. The changing course platform (`src/course`, web, scripts, generated docs/site) was **not functionally audited or executed**; its content was included only in the requested repository-wide publication/secret scan. No repository was initialized, committed or pushed.

Artifacts: `/root/.hermes/cache/scratch/claude-workbench-independent/`. The root supplied for review is **not a Git repository**. A byte-hash manifest substitutes for a nonexistent commit pin. Testing used a scratch copy, not the working source. A final comparison found **65/65 scoped source/data/example/manual/dependency files unchanged** from the snapshot; platform files may still be changing under their owner.

## Independently executed results

| Check | Python 3.12.3 | Python 3.14.9 |
|---|---:|---:|
| Shipped workbench unittest suite | 42 pass, 0 failures/errors | 42 pass, 0 failures/errors |
| Explicit specialized lab invocations | 54/54 exit 0 | 54/54 exit 0 |
| Changed input **and** decision pairs | 27/27 | 27/27 |
| Independently asserted decision pairs and computed-result invariants | 27/27 each | 27/27 each |
| Demo held-out checks | 10/10 | 10/10 |
| Repair exercises / cases per implementation | 9 / 46 | 9 / 46 |
| Reference cases | 46 pass | 46 pass |
| Starter cases | 18 pass, 28 expected assertion misses | 18 pass, 28 expected assertion misses |
| Repair runtime errors | 0 | 0 |
| Independent boundary probes | 84/91 pass; 7 reproduced defects | 84/91 pass; same 7 defects |

The boundary-probe failures are **not** mislabeled shipped-suite failures or expected repair misses. They expose cases missing from the shipped suite, described below. Another 12 source/instrumentation/mutation checks returned 9 pass and 3 isolation-control gaps, grouped as one finding. There were no optional SDK installations or real inference requests.

Exact shipped-suite output tails:

```text
Python 3.12.3: Ran 42 tests in 8.085s / OK
Python 3.14.9: Ran 42 tests in 16.200s / OK
```

The independent command runner returned, for each interpreter:

```json
{"lab_runs":54,"changed_input_and_decision_pairs":27,"repair":{"exercises":9,"reference_passes":46,"starter_misses":28,"runtime_errors":0,"reference_cases":46}}
```

The explicit result checker returned:

```json
{"lesson_variant_pairs_checked":54,"decision_pairs_passed":54,"computed_result_invariants_passed":54}
```

That last total spans both interpreters, not 54 distinct lessons. There were 56 separately retained public CLI commands per interpreter: 54 variants, one demo and one full repair command, in addition to suite-internal invocations.

### Exact reproduction commands

Working directory for public commands:

```sh
cd /root/.hermes/cache/scratch/claude-workbench-independent/tree
```

The initial `/usr/bin/python3.12 -m venv …/venv312` failed because `ensurepip` is unavailable. It was recovered without installing or changing system packages:

```sh
/usr/bin/python3.12 -m venv --without-pip /root/.hermes/cache/scratch/claude-workbench-independent/venv312
python3 -m venv --without-pip /root/.hermes/cache/scratch/claude-workbench-independent/venv314
/root/.hermes/cache/scratch/claude-workbench-independent/venv312/bin/python -m unittest discover -s workbench/tests -v
/root/.hermes/cache/scratch/claude-workbench-independent/venv314/bin/python -m unittest discover -s workbench/tests -v
python3 /root/.hermes/cache/scratch/claude-workbench-independent/run_commands.py
python3 /root/.hermes/cache/scratch/claude-workbench-independent/lab_contract_checks.py
/root/.hermes/cache/scratch/claude-workbench-independent/venv312/bin/python -B /root/.hermes/cache/scratch/claude-workbench-independent/independent_probes.py
/root/.hermes/cache/scratch/claude-workbench-independent/venv314/bin/python -B /root/.hermes/cache/scratch/claude-workbench-independent/independent_probes.py
python3 /root/.hermes/cache/scratch/claude-workbench-independent/deeper_probes.py
python3 /root/.hermes/cache/scratch/claude-workbench-independent/hygiene_scan.py
python3 /root/.hermes/cache/scratch/claude-workbench-independent/fetch_official.py
```

`run_commands.py` invokes, using each clean venv interpreter:

```sh
python -m workbench demo
# Every NN from 01 through 27, explicitly enumerated by the retained runner:
python -m workbench lab NN --variant baseline
python -m workbench lab NN --variant perturbed
python -m workbench exercises --implementation both --expect-starter-fail
```

It uses an explicit environment containing only `PATH`, UTF-8/Python bytecode controls, a scratch `HOME`, and scratch `TMPDIR`. Both venvs have no optional SDKs. The independent tests verify `find_spec('anthropic')` and `find_spec('claude_agent_sdk')` are absent. Python 3.11 was not installed/discoverable; it was not claimed tested.

## Severity-ranked findings

### WB-01 — Medium: the SSE parser can report malformed or terminally contradictory streams as complete

**Location:** `workbench/integration.py:145–189`, also error handling at line 136.

The start branch checks the block *kind* but not required field types. The stop branch validates tool input only when nonempty JSON fragments were accumulated. The delta/stop branches do not apply the exact integer index check used at block start. Stop reason is freely overwritten.

Actual independently executed results, identical on both interpreters:

- A `tool_use` start block with `input: ["not-an-object"]`, followed by block stop, `stop_reason: tool_use`, and message stop returns `complete: true` and the array unchanged.
- A text block with `text: 7` returns `complete: true` and the integer unchanged if no text delta occurs.
- `content_block_stop.index: false` closes integer block index 0 because Python treats `False == 0`.
- A `max_tokens` message delta followed by an `end_turn` delta returns `complete: true`, erasing the earlier terminal truncation signal.
- `{"type":"error","error":null}` raises raw `AttributeError: 'NoneType' object has no attribute 'get'`, rather than the documented controlled `Fault` path.

These are malformed/adversarial protocol inputs, **not evidence that a real provider emits these sequences**. They nevertheless contradict the defensive completion/type boundary taught by this restricted parser. There is no resulting payment, command execution or cross-owner read: later tool validation is separate and the project has no write handlers.

**Recommendation:** validate supported start-block fields, tool input objects even without fragments, exact integer indices on every indexed event, and event/delta/error container types. Reject conflicting terminal stop reasons/state transitions. Add these cases to the shipped parser tests. Do not replace a rejection with fabricated output.

**Evidence:** `independent-probes-12.json`, `independent-probes-14.json`, `sse-defect-reproductions.json` in the scratch artifact directory.

### WB-02 — Medium, optional-live scope: fresh cwd plus `setting_sources=[]` is not full Agent SDK isolation

**Location:** `examples/agent_worker.py:54–63`; setup/limits discussion in `LABS.md:514–520`.

The source correctly sets `tools=[]`, installs a deny-all `PreToolUse` hook, uses a fresh cwd and sets `setting_sources=[]`. It does **not** set `strict_mcp_config=True`, relocate `CLAUDE_CONFIG_DIR`, or disable auto memory. Its SDK process also does not use an explicitly clean child environment.

Current official documentation says global `~/.claude.json` is always read despite empty setting sources, auto memory is a separate input, and MCP configuration/connectors have separate controls. The Python reference documents `strict_mcp_config` defaulting to false and excluding ambient project/user/plugin/connector MCP configuration only when enabled. These are process-start/configuration boundaries, not model-requested tool calls; a `PreToolUse` denial is not proof startup/config loading did not happen.

**Demonstrated:** source controls are missing, and the official isolation premise is narrower than a fresh directory suggests. **Not demonstrated:** an actual ambient MCP process startup, credential leak, paid request or SDK exploit. No live SDK path was run. The default remains safe and returned `SKIP_LIVE` under import/network-attempt instrumentation.

**Recommendation:** before inviting live use on a configured machine, explicitly set an empty strict MCP configuration, isolate the CLI config directory and relevant home/runtime state, disable auto memory, restrict inherited environment, and document managed-policy/host-isolation residuals. Do not describe this example as a sandbox or fully account/config-independent worker. Add SDK-option preflight assertions without claiming they prove live behavior.

**Authoritative references:**

- https://code.claude.com/docs/en/agent-sdk/claude-code-features.md#what-settingsources-does-not-control
- https://code.claude.com/docs/en/agent-sdk/python.md — `strict_mcp_config`, `setting_sources`

**Evidence:** `deeper-probes.json`, locally retained official `agent-features.md:84–98` and `agent-python.md:878,914`. This is a source/documentation finding, not an executed SDK failure.

### WB-03 — Low: malformed tool-loop proposals escape the controlled error contract

**Location:** `workbench/integration.py:241–251`.

`tool_loop([{'calls':[7]}], 'C-100')` raises `AttributeError: 'int' object has no attribute 'get'`. Non-dictionary turns similarly reach `turn.get` before validation. The ordinary malformed *arguments* recovery is tested and works; malformed proposal envelopes are not checked first.

**Impact:** denial of the local run/uncaught Python exception, not unauthorized execution. This helper is currently driven by authored proposal fixtures, so this is not a demonstrated remotely reachable service flaw.

**Recommendation:** validate turn and call containers before access; return `invalid_turn`/`Fault` consistently and test malformed envelopes. The independent malformed-call probe reproduces on both interpreters.

### WB-04 — Low: the shared RPC validator rejects the server's own valid null-ID parse-error envelope

**Location:** `workbench/mcp_common.py:10–11`; server error emission at `mcp_server.py:27,87,93`.

The common validator requires every ID to be a nonempty string or integer *before distinguishing request from response*. The server correctly emits `id: null` when it cannot recover a request ID. Passing its `{'jsonrpc':'2.0','id':None,'error':{'code':-32700,'message':'Parse error'}}` to `validate_rpc` raises `Fault('request ID must be integer or nonempty string')`.

**Impact:** the normal correlated happy path still works; shared response validation cannot consume the server's parse/invalid-request errors. This is a narrow internal error-envelope mismatch, not a claim of broad MCP nonconformance.

**Recommendation:** separate request-ID rules from error-response null-ID rules while continuing to reject booleans and null successful-response IDs. Test the actual server-emitted envelope with the common validator.

## MCP behavior actually verified

This is not a protocol-version string swap. The implementation performs a real child-process exchange: `initialize`, negotiated `2025-11-25` result, `notifications/initialized`, tool discovery/call, read-only resource access and prompt retrieval, correlated replies, flushes, EOF cleanup and child exit. The default trace has six request responses with IDs `[1,2,3,4,5,6]`; the initialized notification produces none.

An independently constructed wire script additionally exercised pre-initialize and pre-ready denials, `resources/list`, `prompts/list`, `ping`, missing and cross-owner orders, caller-supplied identity fields, unknown/write tools, arbitrary file resource denial, unknown prompt/method and duplicate request IDs. It sent **19 objects including one notification**, read **18 responses**, and got child exit 0 with empty stderr. Missing and inaccessible orders had indistinguishable tool-error content. No arbitrary resource path or write registry was available.

Direct retrieval of official docs confirmed the deliberate distinction in `LABS.md:472–484`:

- `2026-07-28` versioning says **“There is no negotiation handshake”** and describes per-request version metadata; it labels `2025-11-25` and earlier initialize-based protocols legacy.
- `2025-11-25` lifecycle specifies initialize response followed by the initialized notification. The workbench pins and implements this era, not modern per-request discovery.

The tool/error shapes also agree with the retrieved legacy tool documentation for the tested subset. HTTP/OAuth, full conformance, production frame/resource hardening, cancellation/tasks, paging/subscriptions, and real Claude host integration remain explicitly unverified/out of scope.

## Security and evidence integrity

- No `eval`, `exec`, `os.system`, unsafe pickle loader or `shell=True` call AST was found in repository Python files. Test strings mentioning dangerous calls are scanner fixtures, not executed calls.
- Workbench subprocess entry points are fixed repository modules. The MCP child has a minimal environment without inherited provider keys; repair modules are allowlisted trusted learner code with four-second subprocess deadlines, explicitly **not** a hostile-code sandbox.
- Lookup checks its separately supplied principal, rejects extra identity/admin arguments, preserves exact order identifiers, and returns only order ID/status/item/delivered. MCP fixes its own principal to C-100. Cross-owner tickets cannot change it. Real authentication is not implemented or claimed.
- The only proposal authorization is implemented action `draft` plus exact boolean approval plus explicit `draft:write`; wildcard scope, truthy strings and refund/send/delete proposals do not grant authority. There are no corresponding external-effect handlers to bypass.
- File checks bind synthetic descriptors to tenant/session/expiry and type/size. They are not real byte/MIME scanning or provider upload isolation. These limits are accurately labeled.
- Step/round/retry/context/token/cost checks execute real local algorithms. Standard truncation, refusal, decreasing stream usage, unsafe replay, fatal auth, ownership and budget boundaries passed the independent probes. Parser gaps above are not excused by those passes.
- Tests use explicit expected actions, boundaries, matrices, monetary strings and call IDs. References do not import expected answers from the case registry. No echo endpoint, fake SDK class, pretend model call or canned inference response was found.
- A second scratch copy changed only underlying synthetic facts: return policy maximum to seven days and a newly added C-100 order `M-6482` with a new item. Unmodified production code recomputed `manual_review` and the real MCP wire returned `Independent synthetic ceramic bird`, without its internal note. This rules out the reviewed demo merely returning fixed success strings.
- Modes are explicit: deterministic rules, authored reference/judge/trace fixtures, application citation identifiers, fictional prices, no model inference. SDK/CLI/surface/OAuth/file-native behavior is not promoted from local fixtures into live evidence.

## Optional SDK and dependency review

Both examples parse as Python, run without optional packages or keys, and exit 0 with `SKIP_LIVE`, `sdk_executed: false`, `paid_calls: 0`. Instrumented default execution blocked optional SDK imports and audited network attempts; neither occurred. Invalid live budgets, missing model and missing key preflights exit 2 without tracebacks. Valid live execution was deliberately never attempted.

Public PyPI metadata returned HTTP 200 for exactly `anthropic==2.15.0` and `claude-agent-sdk==0.2.189`; both declare Python >=3.10. The latter has a Linux aarch64 wheel among its published platforms. Current official API docs expose the native count/create request fields and Agent SDK option/hook/result APIs used here. No definite missing-package pin or nonexistent API parameter was found. **A full dependency install/resolve, CLI startup and account/model compatibility were not tested.** The isolation issue WB-02 must not be hidden behind that limitation.

The native example bounds output, counts input first, sets the native endpoint and disables SDK retries. Its count ceiling is not a currency-spend guarantee. The Agent SDK budget is an estimated stop threshold and its environment output cap is version/model dependent; the manual correctly avoids a strict pre-billing guarantee. No live model, cache, batch, vision, native-citation or thinking result is claimed.

## Repository-wide secret and publication hygiene

The scan read **411 physical files / 4,072,442 bytes**, including ignored caches/build/venv content, with **zero read errors**. Four symlinks were recorded rather than following Python executables outside the repo or re-reading `lib` via `lib64`. The changing platform means this is a scan snapshot, not a final publication freeze.

**No real private credential or user PII was identified.** Findings were manually classified:

- Token-shaped strings in compiled `test_checks` caches are the deliberately constructed repeated-letter `ghp_` scanner canaries in source, not real GitHub tokens.
- `https://user:pass@example.org` is a deliberate invalid URL test, not real credentials. Its apparent email match is likewise synthetic.
- The email in the ignored virtualenv activation script is an upstream script-author comment, not the course user's private data.
- `SECRET_CANARY_91`, synthetic customer/order IDs, `YOUR_EXPLICIT_MODEL_ID`, fictional claims and environment-variable names are harmless fixtures/placeholders, not credential values.
- The four HTML/document-marker hits are the original `web/index.html` and generated `site/index.html`, not copied vendor docs. No `.raw`, PDF, private-key or archive file was present. Research content consists of metadata and bounded excerpts, not full raw retrievals. The independently downloaded official docs stayed outside the repository.

Publication should still exclude ignored `.venv`, bytecode, build output and generated scratch metadata. Their presence in this non-Git working folder is not itself a demonstrated published-secret leak. A final export/archive must be scanned again after the platform owner stops changing files.

## Retained evidence and remaining gates

Key scratch artifacts: `snapshot-sha256.json`, `source-preservation.json`, `tests312.log`, `tests314.log`, `commands-summary.json`, `commands312/`, `commands314/`, `lab-contract-checks.json`, `independent-probes-12.json`, `independent-probes-14.json`, `independent-mcp-wire.json`, `sse-defect-reproductions.json`, `anti-canned-mutation.json`, `deeper-probes.json`, `hygiene-scan.json`, and `official/fetch-manifest.json`.

Only `review/workbench-audit.md` and `review/workbench-verification.json` were authored inside the course root by this review. No production fixes were made. Fix/retest WB-01 and tighten/document WB-02 before a broader safety claim; WB-03/04 are lower-priority contract-hardening items. Final changing-platform review, final publication freeze/scan, optional SDK installation/live execution, non-Linux surfaces and Python versions other than the two exercised here remain outside this approval.

---

## FINAL independent resolution — supersedes the open findings above

**PASS within the requested offline review scope: WB-01–WB-04 independently verified resolved; no open material issue found.** The earlier findings and measurements above are retained as historical evidence, not current blockers. The implementer's `workbench/reports/audit-fixes.json` was read as a change map, not accepted as test proof.

The frozen source was copied to `/root/.hermes/cache/scratch/claude-workbench-independent/final/tree`. All tested application/workbench files still matched their captured SHA-256 after testing. Of **183 non-review source/evidence files**, 179 matched at completion; four concurrently refreshed files were `.github/workflows/ci.yml`, `release/skill-evidence.json`, `research/evidence/audit-fix-checks.json`, and `research/verification.json`. These are another owner's CI/evidence changes, not a workbench-code change or reopened finding; both tested and completion hashes are retained. A Git index now exists (unborn HEAD); the earlier no-Git observation was accurate only for the first review. No staging, commit, publication or source edit was performed by this reviewer.

### Final execution

| Independently rerun check | Python 3.11.17 | Python 3.12.3 |
|---|---:|---:|
| Foundation suite | 25/25, OK | 25/25, OK |
| Workbench suite, including 18 new regressions | 60/60, OK | 60/60, OK |
| Original boundary script, unchanged bytes/expectations | 91/91 | 91/91 |
| Explicit specialized variants | 54/54 | 54/54 |
| Changed input/decision pairs and independent computed-result contracts | 27/27 | 27/27 |
| Demo held-out checks | 10/10 | 10/10 |
| Reference repair cases / exercises | 46/46 / 9 | 46/46 / 9 |
| Starter assertion misses / runtime errors | 28 expected / 0 | 28 expected / 0 |
| Real credential-free Agent worker preflight | pass, 12 checks | pass, 12 checks |

Python 3.11 was discovered at `/root/.local/share/uv/python/cpython-3.11.17-linux-aarch64-gnu/bin/python3.11`; it had not been on PATH during the initial review. Both final venvs were created with `--without-pip`, with no installation or system change.

Exact commands (working directory `final/tree`; `final/` below means the full scratch prefix above):

```sh
python3 final/run_final.py
# Runner executed for each final/venv311/bin/python and final/venv312/bin/python:
python -B -m unittest discover -s tests -v
python -B -m unittest discover -s workbench/tests -v
python -B final/independent_probes.py
python -B -m examples.agent_worker --check-isolation
# Then:
python3 final/run_commands.py
python3 final/lab_contract_checks.py
final/venv312/bin/python -B final/final_extra.py
python3 final/scan_stage.py
```

The suite runner explicitly set `PYTHONPATH` to the scratch `tree/src`, scratch `HOME`/`TMPDIR`, bytecode disabled, and a minimal PATH. The actual Agent child independently uses Python `-I`, so that test-harness `PYTHONPATH` is not inherited into its SDK environment.

### Finding-specific closure proof

- **WB-01 CLOSED:** all original malformed tool-input, integer text, boolean index, overwritten-truncation and null-error reproductions now reject through `Fault`. Exact nonnegative integer indices are checked for start/delta/stop; block/delta/usage/error types are checked before use; terminal reasons cannot be contradicted or followed by content. The new neighboring regression cases passed, while fragmented UTF-8, multiple text/tool blocks, object tool inputs and cumulative usage still pass.
- **WB-02 CLOSED within configuration scope:** inspected the actual launcher and executed both its real clean-child preflight and a separately authored `-I` child that reports its actual environment/flags/cwd. Both interpreters excluded synthetic ambient auth/proxy/Python variables; HOME, config, XDG/runtime/temp and cwd were disposable; config started empty; tools/settings sources/plugins/MCP registry were empty; strict MCP, disabled memory and disabled connectors were explicit. Temporary state cleanup passed. Independently downloaded and SHA-256 authenticated the exact public **0.2.189 source archive**, inspected the real SDK dataclass and subprocess transport without importing it, and verified option names, strict-MCP CLI mapping, explicit empty tools/settings sources, settings propagation and environment-merge behavior. This is not an SDK double or invented inference response.
- **WB-03 CLOSED:** the original `calls:[7]` probe and new malformed schedule/turn/call-envelope regressions return controlled `invalid_turn`, without tool effects or raw Python exception. Ordinary recoverable argument failures remain tested.
- **WB-04 CLOSED:** independently sent malformed JSON to the real MCP subprocess and passed its actual null-ID parse-error response through `validate_rpc`; it is now accepted. Null request/success IDs, boolean IDs and malformed error bodies remain rejected by the new regressions.

No paid/live call, SDK import, CLI session or credential lookup was used. Managed policy/account isolation, OS sandboxing, hard spend/hidden-context limits, and live connector/provider behavior remain explicitly **unclaimed**; they are not reopened findings.

### Final identity and publication safety

| Frozen file | SHA-256 |
|---|---|
| `examples/agent_worker.py` | `e5326640010f35bd2690bbf987d86279e5442b895cd501d8618822606d2639d0` |
| `workbench/integration.py` | `2362c6540d52025c8a981c1d0757331349f0d998cfa9e585146ac57938a7d8a7` |
| `workbench/mcp_common.py` | `c54cfbfb435eac1ec72a9348a0e9120fcd7b1d3e44351a7fea4187e84871aa1b` |
| `LABS.md` | `b24e9e1ccafefbcf3c4d3920f1f74717b8d6e3eea5d1b2322a560a31852007ba` |
| `workbench/reports/audit-fixes.json` | `c59caaf756787761291adc41ee2a06478d1435c38a553d9bc6cc99a312589f5a` |

Read-only `git cat-file` scanning covered the **exact 189 staged blobs / 4,141,251 bytes**, not merely working-tree versions. At scan time all staged blobs matched working files. No real secret, private user PII, dangerous Python execution call or raw/private document/archive candidate was identified. The only credential/email-shaped hits were the already classified `user:pass@example.org` negative-test URL and this audit's discussion of it. Review-file updates made after that scan are necessarily unstaged; this reviewer did not alter the index.

Full final source hashes, exact command paths, outputs and probe evidence are retained in `final/source-manifest.json`, `final/final-execution.json`, `final/commands-summary.json`, `final/lab-contract-checks.json`, `final/final-extra-proof.json`, `final/staged-hygiene.json`, both suite/boundary logs and per-command output directories. `review/workbench-verification.json` now records this final result and final identities rather than presenting historical open findings as current.

**Remaining blocker in this assigned scope: none.** This resolution does not publish or approve unexecuted live SDK/provider features.
