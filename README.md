# Claude Developer Foundations

An independent, original, text-first course for learning to build bounded, testable applications with Claude—and to recognize where a compatible API is **not** Claude.

**START HERE:** get one useful result without a key. Run the first offline workbench case, inspect what changed, then open the local reader. There are no required videos, paid assets, cloud deployments, streaks or fixed study calendar.

**Read immediately on GitHub:** [course contents and all 27 generated chapters](docs/index.md). The Markdown chapters are generated read-only exports of lesson JSON, with hints/answers in GitHub disclosures; no local server is needed just to read. **Browser reader:** the manual GitHub Pages workflow is ready, but publication/setup is not yet verified. After the maintainer enables Pages and explicitly runs it, the intended URL is `https://ramishtaha.github.io/claude-developer-foundations/`—not a claim that this site is live now.

The curriculum contains **27 authored lessons in 9 modules**, mapped by design to the **24 named skills** in the Claude Certified Developer – Foundations guide effective **December 7, 2026**. That is a scope target, not a claim that every authored lesson or skill has passed acceptance. See [coverage and verification status](EXAM-COVERAGE.md). The course is being assembled; strict validation intentionally fails on absent or incomplete lesson references rather than inserting placeholder lessons.

## Start here: seven commands

You need **Python 3.11+**, a terminal, and optionally a browser. The offline runtime uses only the Python standard library. From this repository's root directory, on macOS/Linux:

```sh
python --version
PYTHONPATH=src python -m course validate
python -m workbench lab 01 --variant baseline
python -m workbench lab 01 --variant perturbed
python scripts/check.py
PYTHONPATH=src python -m course build
python -m http.server --bind 127.0.0.1 --directory site 8000
```

Open **http://127.0.0.1:8000**. Stop the server with Ctrl-C. Serve only generated `site/`, not the repository root. If your Python command is `python3`, use it consistently. On Windows PowerShell, first run `$env:PYTHONPATH="src"`, then use the same commands without the `PYTHONPATH=src` prefixes. No API key belongs in these commands.

**What to expect:** the workbench prints deterministic local results using fictional support tickets and policies. This is real program logic over authored fixtures—not a live model response. Compare the baseline and perturbed evidence; do not memorize generated-looking prose. If a lesson/workbench file has not arrived in a development checkout, the command should fail honestly. `--allow-empty` is a foundation-development escape hatch only, never a release quickstart or CI setting.

The static reader needs JavaScript but no bundler, CDN or provider account. It fetches local course data from the local server. It provides semantic Markdown, three expandable theory chunks, course search, print, keyboard-accessible hints/solutions, quizzes and local progress. Answer keys are in public source by design; this is self-study, not an examination platform.

## Choose a finish line, not a deadline

- **Five-minute win:** read one outcome, predict a result, inspect one trace, save your next action.
- **Core mission, roughly 15–25 minutes:** follow the main lab steps, compare changed evidence, explain one invariant.
- **Deep chapter:** use the full authored estimate for theory, examples, independent practice and review. It is separate from the short mission, not a promise to finish the whole lesson in five minutes.

[STUDY-GUIDE.md](STUDY-GUIDE.md) explains how to stop, resume and check understanding without a mandatory workload. Every important explanation belongs in the repository; source links verify details rather than replace teaching.

## Course map

| Module | Lessons | What advances |
|---|---|---|
| 1. First win and mental model | 01–03 | Triage, Messages, tokens and model choices |
| 2. Prompt and output engineering | 04–06 | Failure-driven prompts, validation and evidence |
| 3. Integration that survives failure | 07–09 | Streams, retries, files/images and boundaries |
| 4. Useful tools under hard limits | 10–12 | Schema, bounded loops and authorization |
| 5. Workflow, agent, SDK and memory | 13–15 | Architecture, hooks and context |
| 6. MCP as a reusable boundary | 16–18 | Protocol, local service and remote-auth design |
| 7. Claude Code as an engineering tool | 19–21 | Sessions, reproducible settings and extensions |
| 8. Prove quality; then optimize | 22–24 | Golden cases, diagnosis and measured optimization |
| 9. Secure delivery and readiness | 25–27 | Threat model, capability audit and capstone review |

**MCP version boundary:** the executable local stdio teaching subset is explicitly pinned to **legacy MCP 2025-11-25**, including `initialize`/`notifications/initialized`. The research references **2026-07-28**, whose changed lifecycle removes that initialization pattern. A successful legacy subprocess round-trip is real local execution, **not execution of the latest researched revision**, remote OAuth or every Claude surface. Read the lesson's migration comparison rather than conflating these versions.

The cumulative design is a fictional **support-operations workbench**: source-grounded ticket triage, read-only order lookup and an action proposal that cannot silently execute a sensitive change. Main labs use `python -m workbench lab XX`; follow each lesson's exact directory and steps. The reader's four generic browser fixtures are clearly labeled **supplemental concept checks**, not substitutes for the specialized labs or proof of capstone completion.

## Terminal-only learning and progress

Use `PYTHONPATH=src python -m course list` to find actual IDs. `read LESSON_ID` exposes the chapter, objectives, main lab, exercises, recall, checklist and sources without spoilers. Add `--interactive` to choose `predict`, `hint N` or `solution N`; `quit` exits. `quiz LESSON_ID` gives answer feedback only after submission. `complete LESSON_ID --yes` records a self-reported checklist, not an externally verified credential.

CLI progress is gitignored under `.course-progress/`. Browser progress is separate localStorage; no cloud synchronization or import/merge is implied. Both can export/reset. Corrupt browser storage is preserved with a raw-backup control and blocked saves until an explicit confirmed reset. For CLI recovery, use `progress backup-raw --output NEW_FILE` before `progress reset --yes`. Export files may contain your learning activity; do not commit them.

## Providers: optional, not a prerequisite

Default execution is offline. [PROVIDERS.md](PROVIDERS.md) separates **provider**, **wire format**, **model identity**, **documented features** and **observed verification**. Vultr documents both Messages-compatible and OpenAI-compatible routes; its underlying open models are **not Claude**. 9router is configurable gateway software, not a model identity or native-parity guarantee. This repository's optional adapters are deliberately text-only; all real-provider compatibility is unverified until actually exercised. No external provider request is made by tests or CI.

## Tests and contribution

`python scripts/check.py` runs foundation and available workbench tests, safety checks, content validation and reader generation. CI runs Python **3.11/3.12**, plus JavaScript syntax and parser/progress tests. Node is needed for development JS checks, not the learner runtime. Optional Playwright scripts verify actual browser interactions; they are not a screen-reader or WCAG conformance audit. See [CONTRIBUTING.md](CONTRIBUTING.md), [CONTENT-SCHEMA.md](CONTENT-SCHEMA.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

## Course completion is not certification or eligibility

This repository does not issue an Anthropic credential, verify live Claude proficiency or guarantee an exam pass. The updated exam guide describes **70 items: 60 scored and 10 unidentified unscored**, rather than the legacy 53-item format. Course-local quiz scores are not the official scaled score.

Registration is a separate program decision: the research snapshot reports a partner-organization email restriction despite no mandatory course/credential prerequisite. We have not verified your eligibility, appointment, account access or accommodations. Recheck the [certification FAQ](https://anthropic-partners.skilljar.com/page/faq-certifications), [Pearson notice](https://www.pearsonvue.com/us/en/anthropic.html) and [effective-dated guide](https://cc.sj-cdn.net/instructor/6nizmqk8tpzpfjvt6qmmav7rh/public/1794946771/Claude_Certified_Developer_-_Foundations_Exam_Guide_Updated_Dec_7.pdf) before booking. The dated [course contract](COURSE-CONTRACT.md) and [research](research/pedagogy.md) record provenance and limits.

## Original material and attribution

Original repository prose, code, assessments and fixtures are provided under the [MIT license](LICENSE). Linked official documentation, trademarks and third-party works retain their owners' rights and are not relicensed here. No copied paid videos, official exam items, recalled questions or exam dumps are included. Public project progression in Ed Donner's [LLM engineering](https://github.com/ed-donner/llm_engineering) and [agents](https://github.com/ed-donner/agents) repositories inspired organization only—not copied lessons, code or project data. This project is not endorsed by Anthropic or Pearson.
