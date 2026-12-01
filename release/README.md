# Release evidence: frozen content, separately observed runtime

`skill-evidence.json` is an acceptance record for authored course scope and explicitly bounded local observations—not an exam guarantee, learner-mastery result or live Claude signoff. `verify_evidence.py` is its reproducible, stdlib-only validator. This refresh changes no lessons, research, platform code or public coverage document.

## Current acceptance boundary

- **Frozen content:** all **27 lessons**, all **24 course-local skills**, **81 exercises** and **108 quiz items** are pinned and inspected. Each skill has real theory subsections, an exact independent exercise and an exact scenario question—not merely an objective-label match.
- **Independent audit:** `review/content-audit.md`, final independent retest section, reports **PASS content publication gate; zero open content findings**. Its earlier FAIL remains historical. This is not UI, native-provider or final-runtime approval.
- **Target:** CCDV-F guide effective **December 7, 2026**; documentation snapshot **December 1, 2026**. D-task IDs are course-local navigation labels, not official exam numbering.[4]
- **Runtime handoff:** the owner has now declared code frozen. A single final-current replay **passed all 54 variants and 304 assertions**, with no concurrent runtime changes detected. Its observed tree digest is recorded separately; immutable lesson proof remains distinct from runtime and native-service acceptance.
- **Native/live:** all 24 rows retain specific partial-practice gaps. **Zero full-task native/runtime or live-provider verification claims.** No learner answers were graded and no passing score is predicted.

## Fresh content proof and corrected calibration

The record now includes:

- `frozen_lesson_sha256`: exactly the 27 final lesson files, including corrected 01, 04, 07, 14, 22, 25 and 27.
- `authority_snapshot_sha256`: the course/schema contracts, blueprint and central source manifest.
- `lesson_proofs`: exact source fields, every inline source reference by field, all 81 exercise fingerprints, all 108 question fingerprints/keys, worked-example fingerprints and all 81 theory chunks.
- Each of the 24 task rows retains its substantive theory anchors and now stores its **complete selected exercise and quiz object**, including options, hints, solution, key, explanations and distractor feedback.
- The targeted correction register separately preserves lesson 01’s actual routing solution and all eight edited question objects identified by the audit.

The corrected **lesson 22 six-case worked example was actually reexecuted with Python 3.12**, including its stable case-ID/category assertions:

| Quantity | Observed |
|---|---:|
| TP / FP / FN / TN | **2 / 1 / 2 / 1** |
| Precision | **2/3** |
| Recall | **1/2** |
| Agreement | **1/2** |
| Human-reference positives | **4** |

E22-A/C/D/F are acceptable under the fictional rubric; the correct abstention E22-C is a false negative when the hypothetical judge rejects it. These are authored labels, not a human study or live judge measurement.[38] This example is **separate from the five H1–H5 lab cases**: its correction does not silently relabel or change the historical lab-22 observations.

## Historical local runtime observations—not final-code approval

These runs actually occurred earlier and remain useful provenance. Their timestamps and input hashes are preserved separately; they must not be presented as a new execution against future code.

| Historical check | Recorded observation |
|---|---|
| 27 specialized labs × two variants | **54 commands; 304 parsed-JSON assertions passed** |
| Workbench suite | **60 tests passed** at the recorded runtime snapshot |
| Course/platform suite | **25 tests passed** at that snapshot |
| Nine executable repair references | **46 cases passed**; shipped starters had **28 expected assertion misses**, zero runtime errors |
| Direct extension hook invocation | Two local subprocess cases denied; no native host involved |
| Agent isolation preflight | Clean-child/config checks passed; SDK neither imported nor executed |
| Demo/capstone | Ten original deterministic acceptance cases passed; actual local MCP subprocess |
| Optional native examples, default mode | `SKIP_LIVE`, `sdk_executed=false`, `paid_calls=0` |

The earlier concurrent-edit failure is retained. The independent audit later flagged `examples/agent_worker.py`, `workbench/integration.py` and `workbench/mcp_common.py` as stale runtime pins. They are now **historical observation hashes**, not final content pins. No hash-only replacement is used to turn those old runs into new verification. After the owner declared readiness, this refresh performed one final-current replay: **54 commands and 304 assertions passed**; digest `2af993191a3518e39406c9f6fa32bbe3fadb9ca927981a1891734506412a8288`. The independent 60-test/91-probe gates were reported passed by the parent; this author does not claim to have rerun those suites here.

## All-task index

Each JSON row gives the exact lesson path/heading, real subsection excerpt, exercise prompt, quiz ID, historical executable command and observed baseline/changed assertions, canonical sources, date/runtime and precise unexecuted scope.

| Task | Substantive theory lessons | Historical specialized lab pairs |
|---|---|---|
| D1.1 | 13, 26 | 13, 26 |
| D1.2 | 11, 14 | 11, 14 |
| D1.3 | 11, 13, 15 | 11, 13, 15 |
| D2.1 | 02, 05, 07, 09, 03, 11, 24 | 02, 05, 07, 09, 11, 24 |
| D2.2 | 01, 02, 06, 09, 26 | 01, 09, 26 |
| D2.3 | 20 | 20, 23 |
| D2.4 | 07, 08, 09 | 07, 08, 09 |
| D3.1 | 19, 20 | 19, 20 |
| D3.2 | 21 | 21 |
| D4.1 | 01, 04, 22, 27 | 04, 22, 27 |
| D4.2 | 08, 23, 27 | 08, 23 |
| D5.1 | 03 | 03 |
| D5.2 | 03, 23 | 03, 23 |
| D5.3 | 24 | 24 |
| D6.1 | 15, 19 | 15, 19 |
| D6.2 | 04 | 04 |
| D6.3 | 05 | 05 |
| D6.4 | 06 | 06, 27 |
| D7.1 | 25, 06 | 25 |
| D7.2 | 12, 14, 25 | 12, 14, 25 |
| D7.3 | 18, 25 | 18, 25 |
| D8.1 | 10, 12, 17 | 10, 12, 17 |
| D8.2 | 16, 17, 18 | 16, 17, 18 |
| D8.3 | 16, 18, 21, 26 | 16, 18, 21, 26 |

Every row is **scope taught; partial practice**, with native/generalization gaps—not an unqualified full-task pass. The four generic browser fixtures are supplemental and do not replace specialized workbench evidence.

## Reproduce frozen proof now

From the repository root, using Python 3.11 or 3.12:

```bash
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3.12 -B release/verify_evidence.py --self-test --run-example-22
```

The script:

1. Requires exactly all 24 blueprint IDs and lessons 01–27, with no omitted rows or lesson proof.
2. Checks frozen lesson/authority hashes, every exact theory anchor, complete selected exercises and questions, options/keys/feedback, and all assessment fingerprints.
3. Compares **every canonical source entry and field** with the current manifest; resolves authored aliases by exact URL and rejects omitted/undeclared inline references or missing row source evidence.
4. Checks all recorded assertion values and their task-row links, without pretending to rerun mutable workbench code by default.
5. Checks the explicitly separate legacy direct-source evidence and corrected content register.
6. With `--run-example-22`, executes the exact current frozen stdlib-only block and compares its actual metrics.
7. With `--self-test`, rejects seven in-memory record corruptions: missing source/lesson/task, wrong quiz key, omitted inline references, changed source URL and omitted row assertions. No protected file is changed.

Default execution is static and read-only. A pass is `PASS_FROZEN_CONTENT`, **not** a final-code pass. The script uses explicit checks rather than optimization-sensitive `assert` statements for its validation gates.

## Final runtime replay—completed once after owner readiness

Owner readiness was explicitly provided; one finite replay was executed and passed. No readiness polling was used. CI can reproduce it:

```bash
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3.12 -B release/verify_evidence.py --run-example-22 --run-workbench
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3.12 -B -m unittest discover -s workbench/tests -v
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3.12 -B -m unittest discover -s tests -v
PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3.12 -B -m workbench exercises --implementation both --expect-starter-fail
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src /usr/bin/python3.12 -B -m course validate
```

`--run-workbench` reruns all 54 local variants and checks all 304 stored expectations against **current parsed output**. It compares the runtime tree before/after that finite run and rejects concurrent changes. Its stdout reports a digest of the actually run current tree; it does not rewrite evidence or freeze future code. Intentional code changes may require an audited observation update, not a blind hash swap. A handled rejection can exit zero; nested result state is binding. Lab 04/22 are failing-to-corrected cases, while lab 20 is a precedence change rather than denial.

The default/native-isolation examples and full suite details remain separately reviewable. Do not add `--live` to offline acceptance. Real SDK/provider work requires explicit authorization, bounded spend, selected route/model and its own observed results.

## Source identity and protocol boundaries

`source_ledger` reproduces the **current central manifest**, not a newly renumbered bibliography. Lesson 26’s author aliases remain unchanged: `pedagogy-31` → **84**, `pedagogy-33` → **86**, `pedagogy-35` → **88**, established by exact URL matching. The validator checks the complete mapping and canonical URLs. No research file was edited.

Two official legacy pages were freshly retrieved as **release-local direct source evidence** because they are absent from the central manifest:

- [`legacy-mcp-lifecycle`](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle): initialize-first lifecycle for revision 2025-11-25.
- [`legacy-mcp-transports`](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports): subprocess stdio and newline framing.

Their record entries have `central_manifest_id=null`, retrieval date, small verbatim excerpts and excerpt hashes—not invented central IDs or whole-page hashes. D8.2 links them explicitly. The inspected official passages support lifecycle/framing context, **not broad protocol conformance**. The historically executed pair is a minimal **2025-11-25** subset; researched **2026-07-28** stateless/discovery semantics are separately taught and unexecuted.[53][55]

All other native limitations remain: no actual model comparison/quality study, Agent SDK/native hooks or installed product surfaces, Files/vision byte processing, cache/batch service behavior, real credential rotation or HTTP/OAuth verification. Authored judge labels and retry schedules are declared local inputs, not fabricated provider responses. Exact-topic retrieval is not semantic recall measurement. The capstone’s fixed-principal MCP exercise is separate from its selected-ticket authorization.

No publication, commit, official endorsement or examination outcome follows from this record.

## Central sources for claims above

- [4] [Effective-dated exam guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf)
- [38] [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests.md)
- [53] [Researched MCP architecture](https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md)
- [55] [Researched MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md)
