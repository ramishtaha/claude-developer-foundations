# Independent content audit — Developer Foundations

## Verdict: FAIL publication gate; substantive course, not an empty outline

**Three P2 blocking content defects; no demonstrated P0/P1 issue.** The course has substantial original explanation and useful local work. Repair the lab-section contract for lessons 19–27, reconcile the lesson 22 calibration example, and correct lesson 01’s stale solution before publication. Assessment difficulty also needs editorial strengthening, but no claim of official exam-score equivalence or guaranteed readiness was found.

Scope: all 27 final `lesson.json` objects, their questions/options/keys/explanations, 81 exercise solutions/hint ladders, lab instructions, contract, schema, blueprint, manifest and pedagogy. Deep-read representatives span every module: 01, 04–05, 07/09, 11, 14, 16–18, 19/21, 22/24, 25–27. This is **not renderer, UI, accessibility, platform-documentation or live-provider signoff**; those remain separately owned.

## Measured inventory and execution

| Measure | Observed |
|---|---:|
| Modules / lessons | 9 / 27; three lessons per module |
| Theory words / worked-example words | 38,823 / 8,770 |
| Interruptible theory chunks | Three `##` chunks in every lesson |
| Independent exercises / hint entries | 81 / 243; three hints per exercise |
| Quiz questions / options | 108 / 432 |
| Single-select / multi-select | 80 / 28; required selection count explicit for all multi-selects |
| Retrieval prompts | 95 |
| Course-local skills with non-capstone theory, practice and assessment | 24 / 24 |
| Specialized lab runs | 54 / 54 commands exited zero; all 27 baseline/perturbed pairs executed |
| Workbench unit suite | 42 tests, OK |
| Runnable Python content blocks | 28 / 28 passed, including every worked-example block and lesson 21’s adapter solution |
| Repair tracks | Nine; reference 46/46 cases pass; shipped starters 28 intended assertion misses, zero runtime errors |

Word counts use whitespace splitting of decoded JSON strings, including headings, code and repeated orientation. They are not prose-only depth scores. All raw command stdout/stderr, actual lab reports, runnable blocks, source identities, question measurements and per-lesson metrics are retained in `review/content-metrics.json`.

Execution used a scratch copy of the supplied root, with Python 3.14.9 and no credentials. `PYTHONPATH=<scratch-copy>/src python -m course validate` validated 27 lessons. `python -m unittest discover -s workbench/tests -v` returned `Ran 42 tests ... OK`. Each `python -m workbench lab XX --variant baseline|perturbed` was run in that copy. A zero exit can represent an intentionally rejected case: decisions and result fields, not exit codes alone, were inspected.

Both optional native entry points returned actual `SKIP_LIVE`, `sdk_executed:false`, `paid_calls:0`. No native provider inference, Agent SDK worker, installed Claude Code session, real OAuth, native cache/batch/Files/vision request or real model comparison was executed. Local subprocess MCP execution is real, but synthetic and narrow.

## Blocking findings — severity ranked

### C01 — P2: Nine lab sections still contain only the generic browser supplement

**Exact locations:** `lessons/19/lesson.json:139–145`, `20:139–145`, `21:139–145`, `22:138–144`, `23:139–145`, `24:139–145`, `25:140–146`, `26:140–146`, `27:162–168`; specifically `/lab/steps` and `/lab/expected_observation` in each file. Paths abbreviated after the first are still `lessons/<id>/lesson.json`.

Every listed steps array has only four generic browser instructions. None contains its specialized `workbench lab XX` command. The expected observation also describes that supplement, not the main lab. This violates `CONTENT-SCHEMA.md:26`, which requires the main specialized workflow in `lab.steps`; the four platform fixtures are supplemental only. The correct main commands and predictions do exist in theory, so this is not a claim that these labs are absent or broken.

Actual main-lab outcomes that must anchor those sections:

| Lesson | Baseline → perturbed | Decisive change / evidence |
|---|---|---|
| 19 | `draft_permitted` → `memory_cannot_grant_refund` | Draft/refund intent and memory text change; authority does not. |
| 20 | `managed` → `cli` | Remove managed scalar value; project prompt provenance remains. |
| 21 | `valid_artifact` → `missing_proposal_boundary` | Sibling artifact lacks proposal guidance; inspect `checks.proposal_boundary`. |
| 22 | `calibration_gate_fail` → `calibration_gate_pass` | One fictional judge label changes; FP 1→0, precision 0.666667→1.0; recall unchanged. |
| 23 | `transport` → `format_drift` | HTTP status changes; report category, recovery and separately authored case results. |
| 24 | `within_cost_budget` → `cost_budget_exceeded` | 8,000 cache-read tokens become cache-write tokens; fictional totals 0.005600→0.024000 USD. |
| 25 | `draft_only` → `blocked_untrusted_action` | Authored attack/refund proposal replaces ordinary draft; effects stay zero. |
| 26 | `local_supported` → `fail_closed_unverified` | Route/model changes to unprobed 9router; no fallback. |
| 27 | `proposal_only` → `denied` | Ticket owner changes; ten independent held-out checks still pass, native cache remains unverified. |

**Required correction:** put main baseline/perturbed commands, actual files/fixtures, decision fields, changed evidence, checkpoints/recovery and resume action into these nine lab sections. Label the generic browser check as optional; distinguish its observation from the specialized lab. Reconcile against the actual outputs already retained. This finding concerns authored instructions, not the unfinished renderer.

### C02 — P2: Calibration case descriptions and reference labels disagree

**Exact location:** `lessons/22/lesson.json:14`, `/worked_example`.

The six-case prose describes four acceptable answers: correctly cited, correct abstention, valid conditional and correct paraphrase. Yet `human = [True, False, False, True, False, True]` has only three positives. In the natural listed order, the “correct abstention” is `human=False, judge=False`. No alternative case-ID mapping is supplied to resolve this. The example’s assertions pass because its arithmetic is internally consistent with those labels; execution cannot validate their intended meanings.

**Required correction:** assign stable case IDs connecting descriptions to labels, reconcile the abstention, then recalculate the matrix and metric prose. If the third case is the correctly accepted abstention, its correction produces `(TP,FP,FN,TN)=(2,1,2,1)`, not `(2,1,1,2)`. Alternatively revise the scenario explicitly. Keep the six-case illustration separate from the actual five-case lab dataset, which was executed successfully and is clearly fictional. Do not relabel arithmetic as measured judge improvement.

### C03 — P2: Lesson 01 solution recommends a nonexistent rejection perturbation

**Exact location:** `lessons/01/lesson.json:47`, `/exercises/2/solution`.

The solution says “run the perturbed invalid-result case to test rejection.” Actual lesson 01 changes only `days_since_delivery` from 12 to 31. Both runs produce valid `status=proposal_only` results, with `proposal.action` changing `return_review`→`manual_review`. Neither is an invalid-result or rejection case. The main theory and lab section already describe this correctly; the solution is stale.

**Required correction:** describe the real changed routing boundary, or separately name and invoke an existing validator negative test if rejection evidence is desired. Do not tell learners to expect a failure that this command cannot produce.

## Coverage: all 24 skills have more than lesson 27 mentions

The detailed matrix in the metrics file gives theory lessons, exact exercise indices, assessment question IDs, lab IDs and evidence limitations. These are semantic editorial mappings, not just regex matches of objective labels.

| Domain / local skill | Main instruction and practice before 27 | Assessment examples |
|---|---|---|
| D1.1 architecture/runtime | 13, 26: decision record and bounded workflow | 13 q1/q3/q4 |
| D1.2 SDK/hooks/harness | 11, 14: correlation and mandatory-check design | 14 q1/q2/q3 |
| D1.3 pattern diagnosis | 11, 13, 15: non-progress and retained context | 11 q2; 15 q1 |
| D2.1 Messages mechanics | 02/05/07/09/11/24: typed turns, parser, SSE, media and cache/batch design | 02 q3; 07 q2/q4; 24 q23 |
| D2.2 boundaries/surfaces | 01/02/06/09/26: session ownership and capability limits | 09 q1/q2; 26 q29 |
| D2.3 configuration/SDLC | 20: scalar provenance, manifest and clean-runner design | 20 q5/q6/q7 |
| D2.4 resilience | 07–09: framing, retry policy, ingestion lifecycle | 08 q1/q2/q3 |
| D3.1 Code operation | 19–20: memory, permissions, headless and surface evidence | 19 q3/q4 |
| D3.2 customization | 21: Skill/rule/subagent authoring and hook adapter | 21 q9/q10/q11 |
| D4.1 evaluation | 01/04/22: criteria, holdout, rubric, calibration arithmetic | 22 q14/q15/q16 |
| D4.2 diagnosis | 08/23: first failed boundary and causal recovery | 23 q17/q18/q20 |
| D5.1 generation/options | 03: token reserve, effort and variability analysis | 03 q3/q4 |
| D5.2 selection/release | 03/23: hard gates and rollback decision | 03 q2; 23 q19 |
| D5.3 cost/optimization | 24: disjoint cost worksheet; single/layered/rolling cache and batch transfer | 24 q21–q24 |
| D6.1 context | 15/19: pruning, compaction/isolation/reset and handoff | 15 q1/q3/q4 |
| D6.2 prompt revision | 04: prompt diff and regression/holdout design | 04 q1/q3 |
| D6.3 defensive output | 05: exact parsing, refusal, truncation and consumer states | 05 q1/q3/q4 |
| D6.4 grounding | 06: support vs resolution, full context/retrieval and not-found | 06 q1/q2/q3 |
| D7.1 injection | 25: asset→entry point→effect threat case | 25 q25 |
| D7.2 guardrails | 12/14/25: draft-only gate and untouched executor | 12 q1/q3/q4 |
| D7.3 credentials | 18/25: audience design, scope, redaction and rotation runbook | 25 q27 |
| D8.1 tool design | 10/12/17: schema, minimal projection and truthful errors | 10 q1/q2/q4 |
| D8.2 MCP | 16–18: actual local stdio, resource/prompt reads, remote-auth design | 17 q1/q2/q3 |
| D8.3 mechanism choice | 16/18/21/26: custom/built-in/Skill/MCP comparisons | 18 q3; 26 q31 |

Coverage passes as an **offline engineering and documentation-backed course**, with C01/C02 corrections still required. It does not mean native product operation was demonstrated. In particular, prompt-rule switching is not a measured prompt study; judge-label arithmetic is not a calibrated live judge; metadata ingestion is not vision; a rotation runbook is not actual key rotation.

## Assessment and pedagogy findings

- All 108 keys have valid zero-based indices, aligned distractor explanations and unambiguous selection cardinality. No additional definite wrong quiz key was demonstrated. All 81 exercises have distinct prompts, three hints, a separate solution and an explanation. C02 and C03 show why a structural pass is not semantic signoff.
- Single-select correct positions are 19/22/19/20 across slots 0/1/2/3: no answer-position concentration. Correct answers are uniquely longest in 35/80 (43.75%); only four exceed every alternative by at least 25%: **07 q1, 14 q2, 22 q16, 25 q26**. Edit these localized tells; the evidence does not justify declaring the whole bank length-leaked.
- **Q01, P3:** several choices are plainly irrelevant or absolute instead of close engineering alternatives. Examples: 04 q2’s file-storage distraction, 07 q1’s tone/permissions distractions, 25 q25’s universal immunity claim, and 27 q33/q35’s unrestricted autonomy or official-score options. Lessons 10–18 generally do a better job explaining the nearest alternative and when it would win. Preserve easy early wins, but strengthen transfer/final items with plausible competing repairs. Four omnibus capstone questions are not an independent certification-readiness instrument.
- Original explanatory paragraphs, mechanisms, counterexamples and checkpoints are present inside the course, not replaced by source links. Five-minute entry actions, 15–25-minute core lanes, resume cards and no-streak language support the requested small-win design. This is a design assessment, not clinical evidence of ADHD efficacy or a measured learning-outcome study.
- Solutions and hints are separate JSON fields and are not embedded as unavoidable answers in exercise prompts. Actual concealment, retry controls, keyboard behavior and progress persistence require the separately owned reader/UI audit; they are not approved here.

## Primary-source factual spot-checks

Independent re-fetches were checked against the manifest and lesson claims, not treated as live product tests. Sources below use this audit’s numbering, not the course’s ledger IDs.

- **Tool turns:** stateless-by-default history and unchanged assistant content match the Messages guide; custom tool schemas use `input_schema`. Lessons separate canonical turns from display text and internal custom-harness records.[8][11]
- **Stops/streams:** output-limit handling and distinct server-tool continuation are documented; streaming usage is cumulative and `message_stop` is distinct from a block stop. The course’s stricter local incomplete-result gate is an explicit application policy.[4][10]
- **Structured output/citations:** refusal and token exhaustion are schema exceptions; native citation-enabled document/search-result blocks plus `output_config.format` return 400. The course correctly teaches separate native versus application-ID paths.[2][3]
- **SDK hooks/permissions:** explicit hook denial differs from `{}`/no decision; guidance is not execution permission, and scoped permissions need the actual native semantics. The native integration remains unexecuted, as labeled.[5][9]
- **Cache:** exact ordered prefix and breakpoint placement are supported concepts; local identity traces and fictional rates do not prove actual provider cache hits or billing.[1]
- **MCP boundary:** 2026-07-28 uses `server/discover` and per-request metadata; older revisions used a connection-scoped `initialize` handshake. Lessons 16–18/27 explicitly separate that research baseline from the actual 2025-11-25 minimal local subset. Real observed local exchanges initialize, list/call, read a resource, get a prompt, correlate six replies to seven outbound objects and exit. No modern lifecycle or cross-revision conformance claim is earned or made.[6][7]
- **Exam scope:** the byte-identical re-fetched primary PDF matches the manifest SHA-256, effective December 7, 2026. Its 24 named skills and eight domain weights match the blueprint. The 720 passing standard is scaled on 100–1,000, not a raw quiz percentage. No unsupported pass guarantee was found.[12]

`permissions.md` and `streaming.md` changed byte hashes relative to the manifest snapshot; fetched text was reviewed rather than silently assuming immutable pages. Other spot-fetched technical documents matched recorded hashes. PDF extraction fallback was necessary: local `pymupdf` and `pdftotext` were unavailable, and `web_extract` returned only opening sections; the existing complete extraction was read after verifying its cached PDF is byte-identical to the new download.

No paid-course text or confidential exam bank was accessed. No evidence of copied paid lessons or dumps was found. A scoped 18-token phrase-overlap check against the 11 fetched technical primary documents found no matches in combined theory/worked/question prose. This is not a universal plagiarism certificate; common blueprint concepts naturally recur.

## Required recheck and ownership

Recheck C01 against all 18 affected executions, C02 against case-ID semantics plus recomputed metrics, and C03 against the actual lesson 01 variant. Rerun validation and all executable content blocks after corrections. Strengthen the identified assessment alternatives without inflating readiness claims.

Only `review/content-audit.md` and `review/content-metrics.json` were created in the supplied root. Lesson hashes and the workbench/examples/data bytes still match the pre-execution snapshot. The directory has no `.git`, so a Git status baseline was unavailable; no commit or external write was attempted. Scratch execution/retrieval files are outside the repository. UI and live-native acceptance remain explicitly open, not failed by assumption and not approved by these offline results.

## Sources

[1] https://platform.claude.com/docs/en/build-with-claude/prompt-caching.md
[2] https://platform.claude.com/docs/en/build-with-claude/structured-outputs.md
[3] https://platform.claude.com/docs/en/build-with-claude/citations.md
[4] https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons.md
[5] https://code.claude.com/docs/en/permissions.md
[6] https://modelcontextprotocol.io/docs/2026-07-28/learn/architecture.md
[7] https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/index.md
[8] https://platform.claude.com/docs/en/build-with-claude/working-with-messages.md
[9] https://code.claude.com/docs/en/agent-sdk/hooks.md
[10] https://platform.claude.com/docs/en/build-with-claude/streaming.md
[11] https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use.md
[12] https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf

## Final independent retest — resolution and current content verdict

**Current verdict: PASS content publication gate, with explicit offline/local scope and native execution unverified.** The initial failed audit above is retained verbatim as findings history; this resolution supersedes its open-finding status, not its historical observations. Retested at `2026-12-01T01:59:01.735088+00:00`. No lessons, code, research or generated exports were edited by this reviewer.

| Finding | Final status | Independent proof |
|---|---|---|
| C01 — nine missing main-lab sections | **Closed** | Read all nine current `lab.steps`/observations. All 18 exact baseline/perturbed commands are present; ran every one against a scratch copy of final code and inspected decision/result/safety fields. Changed-evidence reasoning and optional generic supplements are clearly separate. |
| C02 — calibration identity/label mismatch | **Closed** | Read E22-A–F table, code and prose; executed the final block and independently checked variables. Acceptable cases A/C/D/F give four positives and `(TP,FP,FN,TN)=(2,1,2,1)`. Precision `2/3`, recall `1/2`, agreement `1/2`; E22-C is a correctly authored abstention rejected by the hypothetical judge, hence FN. The separate five-case lab remains explicitly distinct. |
| C03 — stale lesson 01 solution | **Closed** | Exercise 3 now predicts the actual routing boundary. Final runs change only days 12→31, `return_review`→`manual_review`, with valid `proposal_only`, human review required and zero effects in both. No invalid-result rejection is claimed. |
| Q01 — trivial/irrelevant distractors in named items | **Closed for targeted correction** | Independently reviewed 04 q2, 07 q1, 14 q2, 22 q16, 25 q25/q26 and 27 q33/q35, including all options, keys and explanations. Alternatives now concern nearby evaluation, processing, lifecycle, security and release decisions; feedback explains the decisive evidence and changed conditions. No wrong key or new material ambiguity found in these eight items. This is not a new psychometric validation of the whole bank. |
| Q02 — four residual length cues | **Closed by final mechanical remeasurement** | None of the 80 single-select correct answers is now at least 25% longer than every alternative. Original flagged items were among the edited targets. Length equality alone does not establish assessment quality. |

**Open content findings: 0.** Separate acceptance limits remain open by design: native provider/SDK/Claude Code product operation, real remote OAuth/modern MCP interoperability, learner mastery and exam prediction; UI/platform/rendering are outside this audit. These limits are not converted into native-proficiency claims.

### Exact final counts and proof boundaries

- **27 lessons / 9 modules**, all 27 accepted by the strict schema validator.
- **38,823 theory words / 9,043 worked-example words** using the original whitespace definition.
- **81 exercises, 243 hint entries, 108 questions, 432 options, 80 single-select and 28 multi-select**, plus 95 retrieval prompts.
- **28/28 executable Python blocks passed** from final JSON, including lesson 22’s corrected reference and lesson 21’s actual local hook subprocess adapter.
- **20/20 final targeted lab commands passed:** 18 for C01’s lessons 19–27 and two for C03’s lesson 01. **79 independent assertions passed**, checking documented command presence, actual fields, numerical boundaries and safety invariants. Earlier 54-lab/unit/repair-suite evidence remains historical; this retest did not silently relabel it as a newly run full suite.
- Fresh `scripts/quiz_audit.py`: all-correct-index totals **32/31/36/37** across zero-based slots; single-select positions remain **19/22/19/20**. The script reports a correct option uniquely longest in **41 questions**, with a ≥10-character lead in **5**; this includes multi-selects and is not the same statistic as single-select-only uniquely longest (**28/80**).
- Exact final SHA-256 values for **107 protected lesson/source/data files**, per-lesson counts, current questions, 24-skill anchors, command stdout/stderr and independent assertions are retained at the top level of `review/content-metrics.json`. The original metrics and original finding wording remain under `historical_audits`.

### Final 24-skill acceptance and release-record caveat

All **24/24 course-local skills** were rechecked for substantive current theory, an original independent exercise with solution, and relevant assessment before relying on the final review chapter. `release/skill-evidence.json` exists; its 24 rows and current matching theory excerpts corroborate the content map. No row remains merely planned. This approves **taught and practiced content with scoped offline/local execution**, not fully executed native tasks or proven learner proficiency. Native operation is documentation-only where stated; actual local legacy MCP transport remains distinct from researched 2026-07-28 semantics.

The release record’s input hashes are stale for **`examples/agent_worker.py`, `workbench/integration.py`, `workbench/mcp_common.py`**. This is recorded rather than repaired outside authorization. It does not invalidate the current content anchors or the final targeted runs, which executed final workbench bytes; it means that record alone is **not final whole-tree runtime/native signoff** for those paths. No new claim of a final full unit suite is made.

`EXAM-COVERAGE.md`’s course-coverage acceptance and quiz-metrics sections/table statuses were updated from this inspection. All lessons and actually executed workbench/content inputs matched their pre-retest hashes afterward. The out-of-scope optional `examples/agent_worker.py` changed concurrently; its final hash and earlier snapshot hash are both recorded, but it was not executed or approved in this retest. No API/network calls or commit were made. Publication content may proceed under these explicit scope labels; overall platform/native acceptance is not implied.

