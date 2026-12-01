# Foundation audit — independent verification

**Verdict:** the offline/safety foundation works on its tested happy paths, but it is not ready for content-integration sign-off. Fix browser progress recovery, technical-text presentation, skip navigation, and CLI access to authored practice. Resolve the fixture/real-lab contract boundary before claiming runnable course coverage.

This is a foundation review, **not** a review of finished lessons. No substantive lessons were present during the checks; their absence is expected and is not a defect. Research, workbench, and renderer contributions were arriving concurrently. Findings below concern the tested foundation, not unfinished concurrent contributions. No implementation, lesson, research, or publication files were changed by this review. No Git repository existed at the root when checked; no init, commit, repository creation, or push was performed.

## Evidence and reproducibility

All proof artifacts are outside the repository at:

`/root/.hermes/cache/scratch/claude-course-verification/`

Key files:
- `commands.json`, `unit-tests.json`, `browser-smoke.json`, `check-foundation-snapshot.json`: exact command arrays, working directories, exit codes, and stdout/stderr.
- `independent_probes.py`, `independent-results.json`: two-lesson real-browser regression probes and recorded results.
- `additional_probes.py`, `additional-results.json`: schema negatives, multi-select, fail-closed live gates, progress permissions, scanner canaries, and SHA-256 identities of reviewed foundation files.
- `cli-probes.json`: real subprocess CLI transcripts, including invalid input, cancellation, labs, confirmation, export, and reset.
- `synthetic-root/`: clearly synthetic two-lesson course; never copied into published content.
- `snapshot/`: source copy used for the write-producing check/build command so the reviewer did not regenerate the repository's `site/`.
- `markdown-390.png`, `markdown-1280.png`, `desktop-or-mobile-390.png`, `desktop-or-mobile-1280.png`, `skip-from-second-390.png`, `skip-from-second-1280.png`: inspected screenshots.

Tests ran with CPython **3.12.3**, separately installed development-only Playwright **1.65.2**, and Chromium **159.0.8154.6**. Initial default-interpreter browser execution returned 2 because Playwright was absent; installing it in a scratch-only venv resolved the blocker. No project dependency was changed. Python 3.11 was not available through the inspected command path and was not independently run. The default interpreter also passed the 19 stdlib tests on Python 3.14.9 before the recorded 3.12 rerun.

### Commands actually exercised

From `/root/claude-developer-foundations`, the following environment made all generated test caches/temp files scratch-only:

```sh
export PYTHONDONTWRITEBYTECODE=1
export TMPDIR=/root/.hermes/cache/scratch/claude-course-verification
export PYTHONPYCACHEPREFIX=/root/.hermes/cache/scratch/claude-course-verification/pycache
export PYTHONPATH=/root/claude-developer-foundations/src
PY=/root/.hermes/cache/scratch/claude-course-verification/venv/bin/python

$PY -m unittest discover -s tests -v
$PY scripts/browser_smoke.py
node --check web/app.js
$PY -m course validate
$PY -m course.live
$PY /root/.hermes/cache/scratch/claude-course-verification/independent_probes.py
$PY /root/.hermes/cache/scratch/claude-course-verification/additional_probes.py
```

From the scratch `snapshot/` working directory, `$PY scripts/check.py --allow-empty` was run instead of the write-producing original.

Actual results:
- Unit suite: exit **0**, `Ran 19 tests in 5.482s`, `OK`.
- Supplied browser smoke: exit **0**, both **1280px and 390px** passed keyboard reveal, wrong-answer/retry, lab perturbation, export/reset, reload persistence; `external_requests: 0`, `page_errors: []`, no horizontal overflow.
- JS syntax: exit **0**, no output.
- Strict validation: exit **1**, `Error: no lessons found (foundation only: use --allow-empty)` — expected release gate, not a bug.
- Snapshot check/build: exit **0**, `python: "3.12.3"`, `lessons: 0`, `security_scan: "passed"`, `mode: "foundation-allow-empty"`, `live_requests: 0`. The last field is the script's declared counter, not an independent packet capture.
- Default live command: exit **0**, `OFFLINE: no request made...`; separately mocking transport to raise if called confirmed **zero transport calls**, even with explicit model/prompt and disposable fake credentials but without `--live`.

## Severity-ranked findings

### F1 — HIGH / data integrity: invalid browser progress is silently discarded and overwritten

**Location:** `web/app.js:6–13,21–23,123–126,132–137`.

**Reproduce:** set the localStorage key `claude-foundations-progress-v1` to malformed JSON, reload, export progress, then submit the synthetic quiz. Also try valid JSON `{"version":1,"lessons":[]}` and save completion.

**Expected:** a persistent recovery warning, access to the original stored bytes for backup, and no destructive save until the learner explicitly chooses a reset/recovery action; progress maps must actually be maps.

**Actual at both widths:**
- The catch briefly sets an invalid-state warning, but fetch completion replaces it with `2 lessons in this build. No API requests are made by this reader.`
- Export downloads `{"version":1,"lessons":{}}`, not the original value that the warning instructed the learner to back up.
- Quiz submission overwrites the original invalid value with the new empty-session result, without reset confirmation.
- Array-valued `lessons` passes the shallow validation. Saving reports `Progress saved in this browser.`, but stored JSON remains `{"version":1,"lessons":[]}` because JSON serialization discards the named properties added to an array.

**Action:** validate complete progress shape; retain corrupt/unsupported raw storage separately; make recovery status sticky; offer raw backup; block overwriting it until explicit confirmed recovery/reset. Add corrupt JSON, unsupported version, array-map, disabled-storage, and successful-recovery browser tests. CLI preservation is stronger: invalid JSON is not overwritten, although its reset command also cannot recover it (see notes).

**Proof:** `independent-results.json` → each `browser[]` object's `invalid_storage_warning`, `corrupt_storage_export`, `corrupt_storage_after_quiz`, `array_lessons_save_status`, `array_lessons_stored`.

### F2 — HIGH / learning usability and accessibility: the technical reading surface is raw Markdown

**Location:** `web/app.js:25–34,53–55`; `web/style.css:10`; deliberately documented in `CONTENT-SCHEMA.md:5` and `CONTRIBUTING.md:26`.

This is **not a hidden parser failure or an XSS defect**: the foundation intentionally uses safe text nodes. It is nevertheless a material mismatch for an interruptible, ADHD-friendly technical course with code, decision tables, and theory chunks.

**Reproduce:** build and open the synthetic lesson containing Markdown headings, emphasis, a fenced Python example, a pipe table, and a reference link.

**Actual at both widths:** the Theory section has **zero semantic subheadings, code elements, tables, or links**. Hashes, fences, pipes, and link punctuation remain literal. Body/code both use the proportional inherited font; the table columns do not align; the embedded reference is not keyboard-focusable. The screenshot confirms legible wrapping, but learners must reconstruct the structure from source syntax. Generic top-level `Theory`/`Worked example` headings do not provide navigation within deep theory.

**Action before substantial lesson integration:** render a small, explicitly supported safe Markdown subset to DOM nodes: heading hierarchy, paragraphs/lists, fenced and inline code, emphasis, HTTPS/reference links, and tables if authors use them. Preserve code whitespace/monospace; constrain prose line length; provide section/chunk navigation and a current/resume cue. Keep HTML inert, restrict link schemes/credentials, retain CSP, and test malicious links/raw HTML. Do **not** fix this with unsanitized `innerHTML`. Coordinate the schema/documentation with the consuming renderer. A newly arriving `tests/markdown.test.js` indicates concurrent renderer work; its implementation was not part of this tested baseline and must be re-reviewed rather than assumed complete.

**Proof:** `independent-results.json` → `markdown_dom`; `markdown-390.png`, `markdown-1280.png`; `desktop-or-mobile-1280.png`. XSS probe remained unexecuted (`xss_executed: false`).

### F3 — MEDIUM / accessibility and navigation: “Skip to lesson” switches to the first lesson

**Location:** `web/index.html:12`, `web/app.js:36–38,138`.

**Reproduce:** open synthetic lesson two, focus `Skip to lesson`, press Enter.

**Expected:** focus the current lesson without changing it.

**Actual at both widths:** hash becomes `#lesson`; the route parser treats `lesson` as a lesson ID, finds no match, and rerenders synthetic lesson **one**. Focus correctly reaches the main element but the learner's current content and unsaved interaction state are replaced. The supplied one-lesson smoke only checks skip-link focus, so it cannot detect this.

**Action:** keep skip-focus navigation separate from lesson routing (prevent default and focus/scroll the main element, or use a distinct route format). Add keyboard activation from a nonfirst lesson and verify both lesson identity and focus.

**Proof:** `independent-results.json` → `skip_from_second_lesson`; `skip-from-second-390.png`, `skip-from-second-1280.png`.

### F4 — MEDIUM / CLI parity: authored practice is inaccessible through the advertised no-JavaScript fallback

**Location:** `src/course/__main__.py:76–81`; `web/index.html:17`; `CONTRIBUTING.md:26`.

**Reproduce:** `python -m course --root <synthetic-root> read one`; inspect the remaining subcommands.

**Expected:** the advertised CLI access without JavaScript should make required lesson material available, with explicit answer/hint reveals where needed.

**Actual:** `read` prints title, three Markdown fields, and only the prediction prompt, then says `Use the reader for hints and answer reveal`. It omits objectives/prerequisites, prediction answer/explanation, exercise prompts/hints/solutions, retrieval prompts, checklist, source list, and next lesson. `quiz` and `lab` do not expose those omitted exercises/answers. A learner following the noscript fallback cannot complete authored independent practice without manually opening JSON.

**Action:** add CLI sections and explicit reveal commands/interactive prompts for all required material, or narrow the fallback promise and document its limits. Prefer full terminal parity for an offline course. Add a CLI transcript test whose fields have distinct marker strings so omissions cannot be hidden by repeated sample text.

**Proof:** `cli-probes.json` → `read one` command and exact stdout; `independent-results.json` → `cli_read_missing` (prediction answer, exercise prompt, retrieval prompt, source-only URL all absent).

### F5 — LOW / robustness: malformed URL fragment throws an uncaught page error

**Location:** `web/app.js:37,138–139`.

**Reproduce:** after loading the reader, navigate to fragment `#%`.

**Expected:** benign unknown-route handling and usable current/default content.

**Actual:** `decodeURIComponent` throws `URI malformed` on hashchange. Initial-load rendering exceptions also share the fetch failure catch, which misleadingly reports a local-data loading problem.

**Action:** guard decoding, distinguish route/render errors from fetch errors, and test malformed encoding and unknown IDs separately.

**Proof:** `independent-results.json` → `malformed_hash_errors` at both widths. Normal supplied-smoke paths had no page errors.

## Authoring integration gate: four fixtures are not four general lab engines

This is a capability/contract boundary to settle, **not a bug report about absent lessons**. `CONTENT-SCHEMA.md:26–34` mandates exactly one of four IDs and forbids executable lab code/tool commands. `src/course/labs.py:5–23` accepts only the ID and a binary variant. There is no learner code input, lesson-specific dataset, implementation submission, or assertion runner. Running every fixture produced only the documented fixed baseline/perturbed outputs:

| Fixture | Actual exercised mechanism | Narrow teaching affinity | What it does not verify |
|---|---|---|---|
| `message-boundary` | Switch between two fixed documents and canned boundary explanations | Trust-boundary reasoning, D7.1 | Injection detection, adversarial robustness, model obedience, enforcement in a real application |
| `tool-allowlist` | Exact membership test for `read_document` versus `delete_file`; executes neither | Deterministic permission gate, D7.2 | Tool schema validation, tool IDs/results, loop termination, authorization identity, MCP |
| `budget-cap` | Compare fixed 256/2048 token requests to cap 512 | One output-token policy, small part of D5.3 | Token counting, context/reasoning cost, pricing, cache behavior, batching, usage accounting |
| `evidence-check` | Toggle known/unknown office hours and return canned citation/abstention | Grounding/not-found decision, D6.4 | Retrieval, citation resolution, output parsing/validation, judge calibration, quality evaluation |

The first two overlap around a trusted/untrusted guardrail decision; none is a user-implemented integration exercise. Eight labeled simulations are useful prediction demonstrations, not proof of all 24 blueprint tasks or a cumulative capstone. In particular they cannot satisfy the actual local MCP round-trip, multi-block stream reconstruction, retry fault injection, Agent SDK hooks, Claude Code configuration/extension, evaluation metrics, or end-to-end workbench assertions required by `COURSE-CONTRACT.md:213–239`.

**Required handoff rule:** an author may reuse one to illustrate an appropriately narrow decision, but must not relabel the nearest fixture as a completed MCP/streaming/SDK/evaluation lab. Keep three evidence classes distinct: theory/decision walkthrough; deterministic fixture demonstration; actual local executable contract/protocol exercise. Agree an additional safe local-lab/companion-artifact path and its verification contract, or explicitly narrow the planned deliverables. Do not make the browser execute lesson/model strings. Add richer deterministic engines in implementation-owned files with tests if needed; do not smuggle commands into a schema that forbids them. Repeat browser/CLI verification against real authored content after integration.

**Proof:** full eight fixture outputs in `independent-results.json` → `fixture_outputs`; unknown fixture rejection in `additional-results.json` → `schema_negative_cases`.

## Safety and schema checks that passed

- The ordinary CLI has no network operation and does not import the live adapter. Reader network events were same-origin loopback assets/data only, with **zero external requests** in both browser sizes.
- Native Anthropic and compatible requests have different endpoint/header handling. Explicit provider/model, user environment key, and `--live` are required before sending. Tools/cache/stream, output tokens above 4096, retries above zero, and timeout above 30 seconds failed before transport in independent probes. No paid call, provider account, personal gateway, or real key was used.
- The real HTTP worker was exercised by the stdlib suite only against an owned ephemeral loopback fixture with disposable credentials. One-request behavior, rejected redirect, bounded timeout, and response size cap passed. This does **not** verify Anthropic/Vultr/9router live compatibility, TLS to those providers, native feature semantics, usage/billing, or SDK behavior. The actual round-trip fixture uses the native response shape; compatible transport is covered by construction/parser tests, not an independent provider round-trip.
- Text-node rendering plus CSP kept the raw script probe inert. Returned live text is JSON-escaped and untrusted, never executed. Redirects and inherited proxies are disabled. Public-HTTPS validation is intentionally not a hosted SSRF/DNS-rebinding boundary, as SECURITY.md already explains.
- Independent pattern scanning found no recognized API/GitHub/private-key shapes or personal-domain matches in **42 then-present text files**; this is a bounded heuristic result, not a universal secret-absence guarantee. Do not confuse fake scanner canaries in scratch with leaked credentials.
- Validator agrees with the documented exact-key schema, zero-based JSON answers, aligned distractor arrays, boolean exclusion for integers, valid source URL syntax, references, duplicate detection, symlink restrictions, and prerequisite cycles. Ten additional malformed schema cases were rejected. No type/key mismatch was found in the tested schema contract.
- A genuine multi-select question rejected a partial selection (`Quiz score: 0/1`) and accepted exact `1,3` (`Quiz score: 1/1`). CLI progress file mode after atomic save was **0600**. Normal browser progress survived reload; confirm-before-reset and export worked in supplied smoke. Both stores remain separate and self-reported.

## Nonblocking limitations and regression additions

- **Scanner scope:** `scripts/check.py:29–33` excludes root Markdown and `research/`, and recognizes a narrow subset of token shapes. Identical disposable GitHub-shaped canaries in scratch `README.md`/`research/evidence.md` returned no findings, while `src/canary.py` was flagged. Widen release secret scanning to all publishable files and expected provider token formats; the existing `security_scan: passed` is not whole-repository certification. Proof: `additional-results.json` → `scanner_root_research_canaries`, `scanner_src_canary`.
- **Completion/resume:** completion is a single monotonic boolean. Uncheck a saved item and save: the UI refuses, then reload rechecks everything. Only global reset clears it. No per-item checkpoint, last active section, saved prediction, or exercise draft exists. Do not advertise granular ADHD resume support yet; consider per-lesson clear/reopen and bounded checkpoints. Proof: `uncomplete_attempt_status`, `unchecked_item_after_reload`.
- **CLI corrupt recovery:** invalid progress bytes are safely preserved, but even `progress reset --yes` returns 1 because constructor parsing happens before reset. Document manual backup/removal or implement an explicit raw-backup recovery path; do not silently erase invalid data. Proof: `additional-results.json` → `corrupt_cli_reset`.
- **Acceptance limits:** no screen-reader session, axe audit, real authored lessons, third-party provider request, exam-content editorial review, or finished capstone test was performed. Chromium at two widths plus real keyboard flows is smoke evidence, not a WCAG conformance or pedagogy claim. A passing 19-test suite does not establish those untested properties.

## Recommended integration order

1. Protect invalid/unsupported progress and separate skip focus from lesson routes.
2. Finish and independently verify the safe semantic technical renderer; retain the demonstrated XSS/network boundaries.
3. Reconcile real local-lab evidence with the fixed-fixture schema before parallel authors equate fixture reuse with runnable skill coverage.
4. Provide full CLI practice access or explicitly correct the no-JavaScript promise.
5. Rerun strict validation, full tests, two-lesson route/storage regressions, and browser paths against authored content; review the capstone and task-level coverage separately. Do not publish or claim certification readiness on the foundation smoke alone.
