# Platform final audit — v2 retest

**Verdict: PASS for the platform scope tested at the hashes below. Prior F1–F5 regressions are fixed. No blocking platform defect remains in this snapshot.** One low-severity theory-chunk grouping issue remains. This is not whole-course, lab-correctness, certification-readiness, or live-provider acceptance; those reviews are separate.

Only this report was written in the repository. All copies, virtual environments, progress stores, downloads, screenshots, and probes are outside it. No implementation/content fixes, commits, publication, provider requests, or real credentials were used.

## Frozen target and proof

Final snapshot: **2026-12-01T02:00:23.492852+00:00**.

Authoritative evidence directory, abbreviated **`E/`** below:

`/root/.hermes/cache/scratch/claude-course-verification/research-audit/platform-final/final/`

- `source-hashes.json`: hashes of every copied source/content/export file; SHA-256 of this manifest is `081d735f08e06a5bc11253ab7cbe7649f4f97aeeb8cb1778fa65b43947fe89ca`.
- `commands.json`, `readme-check.json`: exact commands, environment path setting, cwd, exit codes and unabridged stdout/stderr.
- `real-browser-results.json`: all 27 real chapters at both widths, regression/recovery checks, browser errors and request observations.
- `cli-provider-export-results.json`: real CLI transcripts for all chapters, disclosure controls, provider gate cases, export checks and final source-drift classification.
- `final-summary.json`: key hashes, SDK-example fail-closed transcripts, Pages security assertions, generated-site inventory.
- `run_commands.py`, `browser_final.py`, `cli_provider_exports.py`, `final_checks.py`: executable probes; `fresh-copy/` is their frozen course target.

Key SHA-256 identities:

| File | SHA-256 |
|---|---|
| `web/app.js` | `d79a9f574ca2801c22d81e3a5bfde3b46883ae0760d0e7fe353752a27fd8132a` |
| `web/markdown.js` | `adedb7195e8e81665620dad240b518efce65fd813a838b44570b85bdd34f0209` |
| `web/progress.js` | `db1efd81f298feddb1b221bcd3a1847c95c6e2487ec7ab064daa980da56d2487` |
| `src/course/reading.py` | `f133fcb86581fff25794a18e42a77e656ac2da8c898ff043ea3537509fcceee7` |
| `src/course/__main__.py` | `8bc89b17b075a78cb30be9f1f2017189d36646b6450264005f8872e322bb1183` |
| `src/course/live.py` | `a6b87fd13d7621dea3778a199e841f1e9e8505d86dc451281f059068406812e5` |
| `scripts/check.py` | `fa361243185efe6c215f66d0248e1950a6a9bdba3edc157401ac02871024d7ff` |
| `scripts/export_chapters.py` | `cab3bdfe157822843b14a248425f414299346bea4372bf037d5932cfa54c65cd` |
| `README.md` | `0547a2d2b26251ce973265033fd6cc5cdd4abec72a5bd1c400777caa7ce6b64b` |
| `.github/workflows/ci.yml` | `3dea5a108a66baa3f859dc501de52c52187c9abc3248573fc54f2b38a6afa8e3` |
| `.github/workflows/pages.yml` | `eddedfcf4513848484e4691623e51fc706ba66588c543c315e96c5f354d64180` |
| Generated `site/course.json` | `f861f052a7ddc6880c56fa6af16aff370fa103ff55941fa3c409bc78c1cb132e` |

## Fresh README quickstart — PASS

Created an isolated source copy and a new **Python 3.12.3** venv using `/usr/bin/python3.12 -m venv --without-pip`. Verified that `pip`, `anthropic`, `openai`, `requests`, and `playwright` were **absent** from that venv. No package installation was needed for the learner quickstart.

From `E/fresh-copy`, with `python` resolved to `E/fresh-venv/bin/python`, executed the README's commands rather than substituting an install/build recipe:

```sh
python --version
PYTHONPATH=src python -m course validate
python -m workbench lab 01 --variant baseline
python -m workbench lab 01 --variant perturbed
python scripts/check.py
PYTHONPATH=src python -m course build
python -m http.server --bind 127.0.0.1 --directory site PORT
```

The server used an owned ephemeral loopback port instead of fixed 8000, then the actual generated reader was opened in Chromium. Exact port/argv are in `real-browser-results.json`; the subprocess server log is `http-server.log`. Temp files and Python caches were redirected into scratch; provider key/base/auth variables were excluded.

Results:
- Validation: exit **0**, `Validated 27 lesson(s). Source links were not fetched.`
- Baseline: exit **0**, `return_review`, delivery age 12, `proposal_only`.
- Perturbation: exit **0**, `manual_review`, delivery age 31, `proposal_only`.
- Strict check: exit **0**. Foundation: **25 tests**, `OK`; current workbench suite: **60 tests**, `OK`. The originally reported **42-test** workbench baseline also passed in the first snapshot; concurrent auditors added regression tests, so **60**, not 42, is the final measured count.
- Check also passed JS syntax, Markdown/parser and progress regressions, whole-publishable-tree heuristic secret scan, main-lab linkage, export freshness and reader generation. Its final JSON reports `lessons: 27`, `mode: strict`, `security_scan: passed`, `live_requests: 0`.
- Build: exit **0**, `Built 27 lesson(s)`.
- Markdown freshness: exit **0**, `Verified current 27 Markdown chapters and contents index.`

The declared `live_requests: 0` is a script report, not a packet capture. Separate browser request instrumentation and guarded adapter probes below provide the additional observed boundary evidence.

### Concurrent integration history, not unresolved failures

Early copies honestly failed the strict gate on missing main commands in lessons **19–27**. A later copy caught in-flight workbench regression tests and briefly stale chapter exports. These outputs are retained in the parent evidence folders, not suppressed or counted as final passes. After the owning authors' changes, a **new clean copy and venv** produced the passing final result above. All 27 final browser chapters have **zero main-lab integration warnings**. No changes were made by the reviewer to obtain that outcome.

## Prior findings — independent closure

| Finding | Final result and exercised proof |
|---|---|
| **F1: corrupt browser progress loss / array acceptance** | **FIXED.** At 1280 and 390, malformed JSON, `lessons: []`, and unsupported version each produce a persistent recovery notice. Original-byte backup is exact; quiz saves do not overwrite the original value and say **in memory only**. Session export retains new work separately. Canceling reset preserves original bytes. Confirming reset creates valid empty progress, hides recovery notice, and restores actual saving. Disabled localStorage also shows an honest session-only warning. |
| **F2: plain-text Markdown** | **FIXED for semantic technical rendering.** All chapters render headings and distinct prose/code elements; the adversarial renderer test additionally exercises emphasis, lists/references, table structure and fenced code. Code is monospace, prose is bounded, tables scroll within their container, and no document-level overflow occurs at either width. Theory expands/collapses, search reaches closed theory, and print events expand theory without opening closed answers. See low-severity chunk caveat below. |
| **F3: skip link changes lesson** | **FIXED.** Navigate using the real TOC to lesson 02, focus `Skip to lesson`, press Enter: lesson 02 and hash remain unchanged; main receives focus. Both widths pass. |
| **F4: incomplete CLI / missing practice** | **FIXED.** Real `read` subprocesses expose required public fields for **all 27 lessons**, including exercise prompts, main-lab steps, expected observations, retrieval, checklist, sources and next lesson. Interactive subprocesses explicitly reveal every prediction/hint/solution. A unique-marker test proves default read/quit reveal nothing, `hint 1` advances one hint only, `solution 1` reveals only the requested solution, and `predict` reveals only prediction feedback. |
| **F5: malformed hash error** | **FIXED.** `#%` on hashchange and reload falls back without exception; unknown IDs also render safely. Both widths pass with no page errors. |

CLI corrupt-state recovery is also fixed: byte-preserving `progress backup-raw --output NEW_FILE` succeeds with mode **0600**; unconfirmed reset refuses and preserves bytes; `reset --yes` recovers valid empty JSON. Real quiz submission/export was separately exercised. Browser/CLI stores remain explicitly separate.

## Real 27-lesson browser — PASS

Browser: Chromium **159.0.8154.6**, Playwright **1.65.2** in a separate development-only scratch venv; Node development checks used **v26.12.1**.

At **1280×900** and **390×900**:
- Navigated **every chapter 01–27** and matched its real title, three disclosures, authored quiz-form count, semantic heading presence, and main/supplemental sections. All **108 quiz forms** per course build render without pre-revealed answer feedback.
- Used keyboard Space to open an actual hint in **every chapter**, submitted a wrong first-question choice, then retried its correct selection. This is **54 chapter/viewport interaction paths**, not a synthetic-only smoke.
- Exercised empty submission, keyboard prediction reveal, baseline/perturbed supplemental simulation, completion save/reload, exported persisted completion/quiz result, checkpoint/resume navigation, per-lesson reset cancel/confirm, search, print-event restoration, global reset and corrupt-state recovery.
- Reload does not automatically open saved quiz answers. Supplemental simulation alone does **not** mark the main lab complete.
- Main lab is labeled **specialized workbench**; supplemental fixture is labeled **not the main lab**, with deterministic/not-model/no-spend boundaries visible.
- **Zero external requests, zero page errors, zero document-level horizontal overflow** across the observed flows. No source links were followed to outside sites.

The shipped synthetic browser smoke also passed at both widths, independently of these real-content checks (`platform-final/latest/synthetic-browser.json`; the foundation files are unchanged from that run).

### Markdown/XSS/link safety — PASS

Used the actual `CourseMarkdown` implementation in the running reader, rendering raw `<script>`/remote `<img onerror>`, JavaScript/data/protocol-relative/credential/backslash URLs, a quote-bearing HTTPS URL, safe HTTPS and source-reference links. Results:
- Script/image markup remains literal text; no script/image elements or event attributes are created; injected flag remains unset.
- Unsafe URL cases produce no anchors. Valid/reference links carry `noreferrer noopener`; a quote-bearing allowed URL remains an href value, not executable attributes.
- Headings, strong/emphasis, fenced code and table are actual elements. CSP remains restrictive and there is no CDN dependency or HTML-parser injection path in the inspected renderer.

Proof: `real-browser-results.json` → `markdown_adversarial`; inspected screenshots `real-theory-390.png`, `escaping-390.png`, `escaping-1280.png`. This is targeted adversarial smoke, not a formal XSS proof or WCAG certification.

## Markdown exports / no JSON-only curriculum — PASS

All **27** generated chapters and the index exist and pass the real freshness command. Each prediction/hint/solution/quiz-answer block is contained in an **unopened `<details>`** disclosure; each chapter's disclosure count matches its authored schema. Public exercise/retrieval/source material is present outside answer disclosures. Source remains available intentionally; this is concealment for study, not examination security.

A scratch-only stale edit to `docs/lessons/01.md` made the real export checker return **1** naming that chapter; restoring its original bytes restored the frozen export. No repository export was edited. These exports provide a GitHub-readable curriculum in addition to the JavaScript reader and CLI. GitHub's hosted rendering itself was not deployed or authenticated during this test.

## Opt-ins, bounds and CI/Pages — PASS within stated limits

- `course.live` defaults offline. **41** guarded argument/configuration cases exercised all three profiles, missing model/key, unsupported tools/cache/stream/thinking/schema flags, unknown profile/feature, excessive token/timeout/retry values and invalid lower bounds. Every non-default invalid live case failed before transport; the mocked transport call count was **zero**. Five additional direct constructor negatives cover unknown capability/provider, UTF-8 prompt size and boolean-as-integer caps.
- Valid construction remains distinct for native Messages, Vultr Messages and compatible chat. Hard application limits are 16000 UTF-8 prompt bytes, 4096 output tokens, 30 seconds, zero retries; real worker loopback tests cover response size, redirect, timeout and no retry. Unsupported returned tool/thinking blocks are rejected. No live-provider compatibility was inferred.
- Optional native SDK and Agent SDK examples both return **SKIP_LIVE** without their SDKs installed. **13** default/invalid subprocess cases rejected missing opt-in requirements, excessive caps, unknown options and unsupported streaming. Native input/output ceilings and Agent output/SDK-budget ceilings fail closed. These examples have different documented limits from `course.live`; their budgets are not monetary guarantees.
- The actual clean-child `examples.agent_worker --check-isolation` preflight passed all checks, reported `sdk_imported: false`, `sdk_executed: false`, `paid_calls: 0`, and confirmed temporary-state cleanup. It is configuration preflight, not live SDK execution or an OS sandbox claim.
- CI and Pages workflows use SHA-pinned actions, source `contents: read`, no provider secret references and no `--live` commands. Pages is **manual workflow_dispatch only**, builds main through the strict check, uploads only `site/`, and grants Pages/OIDC writes only to the deployment job. Generated site contains exactly six expected static files, not the repository, progress stores or raw research cache.
- **No workflow, Pages deployment, GitHub setting, or provider call was triggered.** Pages configuration and public URL remain unverified as the README states. Python 3.11 and Windows quickstart were not independently executed here.

## Remaining issue — LOW, nonblocking

**PF-01 — Intro consumes a chunk slot; authored Chunk 3 is merged into Chunk 2.**

Location: `web/markdown.js:78–95`, particularly grouping prefatory blocks before the first heading and then merging every group after the third into slot 3; `web/app.js:79–88` promises three interruptible chunks.

Reproduce on real lesson 01: expand all theory. Disclosure 1 contains the introduction; disclosure 2 contains authored **Chunk 1**; disclosure 3 contains both authored **Chunk 2** and **Chunk 3**. The last authored chunk cannot be independently collapsed. No text is lost, and all three authored headings are semantic; do not mistake this for the former raw-Markdown defect.

Recommendation: render introduction outside the chunk count, or assign disclosures to the authored chunk headings instead of merging the last conceptual chunk. Avoid duplicated summary/body headings if practical. Proof: inspected `E/real-theory-390.png`; current parser grouping at the exact hash above. This does not block the exercised reading, safety or progress paths.

## Scope boundary

The platform is ready for the other independent content/workbench findings to govern the next integration decision. This audit does not approve lesson factual accuracy, all lab semantics, full repair tracks, exam readiness, native Claude/SDK proficiency, hosted accessibility conformance, personal eligibility, billing behavior, live provider identity, publication, or the mutable repository after this snapshot. Coverage/status prose and audit/report outputs were changing concurrently; the final drift check found no change to tested lesson JSON, generated chapter exports, or platform implementation at that point.
