# Contributing and local verification

The learner runtime needs Python **3.11+** and the standard library only. CI verifies **3.11 and 3.12**. Browser JavaScript requires no bundler/CDN; Node and optional Playwright are development-only checks, not learner setup. Begin with [README.md](README.md) and [CONTENT-SCHEMA.md](CONTENT-SCHEMA.md).

## Run locally from the repository root

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
python -m unittest discover -s workbench/tests -v
node tests/markdown.test.js
node tests/progress.test.js
python scripts/check.py
PYTHONPATH=src python -m course build
python -m http.server --bind 127.0.0.1 --directory site 8000
```

On Windows PowerShell, set `$env:PYTHONPATH="src"` once and omit the POSIX prefixes. Serve **only** `site/`, on loopback. Source/data files may include local work; never serve the repository root. No external provider request belongs in checks or CI. Local loopback HTTP/protocol fixtures are permitted when owned, ephemeral and synthetic.

`check.py` discovers the separate foundation and `workbench/tests` suites, runs JS tests/syntax when Node is available, scans publishable text, strictly validates lessons and builds the reader. CI provides Node and never skips JS checks. The explicit `--allow-empty` switch exists only for initial foundation development: it is absent from release commands/CI. Empty lessons, missing references and malformed content are release failures, not reasons to insert fake placeholders. A root-workbench package/test suite is required in strict mode.

## Content contract and ownership

Each author writes assigned `lessons/<id>/lesson.json`, with embedded Markdown as the sole teaching source; no duplicate lesson `.md`. Unknown schema keys/aliases are rejected. Coordinate IDs/references while authors work in parallel. Use three meaningful `##` theory sections for block-preserving disclosures. Supported Markdown is a safe local subset (semantic headings, paragraphs, inline/fenced code, emphasis, flat lists, blockquotes, pipe tables and HTTPS/source-reference links). Raw HTML is inert and external images/scripts are not loaded.

Write original deep explanations, counterexamples, worked failures, independent exercises, hint ladders and distractor reasoning. Source links verify claims; they must not replace teaching. Validate sources editorially as well as syntactically: offline tests do not fetch links. Preserve effective-dated exam boundaries and document provider/model conditions. No copied paid content, official/recalled exam questions or exam dumps.

**Main labs live in `workbench/`, not the four generic fixtures.** Lesson `lab.steps` must name directory, exact specialized commands, perturbation/checkpoints and recovery. Written commands stay inert in the reader. `lab.expected_observation` is shown prominently. `lab.lab_id` selects only a supplemental browser concept check; it is never main-lab completion evidence. Neither route runs arbitrary lesson/model strings. A deterministic transcript proves a particular local contract, not real model quality or native protocol parity.

## Test-first code changes and evidence

Add a failing behavior test, observe its intended failure, implement minimally, rerun the full suite. Use actual subprocess/browser execution rather than invented output. Test samples are clearly synthetic, created in temporary directories and never published as lessons. Cover negative/boundary cases, not only happy-path snapshots. Do not weaken validation to accommodate broken authored data.

CI uses read-only repository permissions, pinned action revisions and no API keys. It runs `python scripts/check.py` on both Python versions and explicit JS checks. An Actions workflow file is configuration, not proof that remote CI ran; report local and remote results separately. Content counts come from actual files, and question/progress counts from actual lesson data.

The source safety scan rejects execution primitives and `shell=True` in implementation Python and searches publishable text—including root documentation and research—for a bounded set of credential patterns. It skips generated/build/git/virtualenv trees and never prints matched values. It is a heuristic aid, not a guarantee that no secrets or vulnerabilities exist. Also review diffs and use an independent security/content reviewer.

## Browser regressions

With Playwright and Chromium installed in a disposable development environment:

```sh
python scripts/browser_smoke.py
python scripts/browser_regressions.py
```

The first uses a synthetic temporary course and checks Markdown/XSS, theory search, keyboard hints/reveal, submitted quizzes, supplemental perturbation and progress export/reset at desktop/mobile widths. The second uses two synthetic lessons to reproduce the independent audit's corrupt/unsupported/array progress, raw backups, blocked overwrite, confirmation recovery, disabled storage, nonfirst-lesson skip navigation, malformed fragments and real counter regressions.

These are real browser smoke tests, not a screen-reader/WCAG audit or proof of finalized lesson pedagogy. After all authored files arrive, run `python scripts/browser_course.py` for the separate real-27-lesson integration. It strictly requires 27 lessons and exercises real authored text at both widths, while using isolated temporary assets/progress. Its rendering checks are not editorial acceptance or proof that terminal main labs were completed. `check.py` separately rejects missing exact baseline/perturbed workbench commands in `lab.steps`, even if supplemental instructions exist. Do not poll contributors or silently certify partial arrivals.

## Terminal parity and progress recovery

`PYTHONPATH=src python -m course read LESSON_ID` displays all nonspoiler sections. Add `--interactive` for `predict`, `hint N`, `solution N`, `quit`; nothing reveals automatically. `quiz` gives feedback after submission. `course lab` is a supplemental check; main commands appear in `read` and the browser.

CLI state lives in gitignored `.course-progress/progress.json`, atomically written using a private temporary file. Browser localStorage is separate, with actual question attempts, self-reported checklists and a next-action cue. No progress import/merge/concurrent CLI writer support is claimed. Browser corrupt/unsupported state is never implicitly overwritten: its original raw backup remains downloadable and saves stay blocked until confirmed reset. Disabled storage permits session-only work/export without pretending to save.

```sh
PYTHONPATH=src python -m course progress export > course-progress-backup.json
# For malformed/unsupported CLI data: copy original bytes without parsing.
PYTHONPATH=src python -m course progress backup-raw --output course-progress-original-backup.bin
PYTHONPATH=src python -m course progress reset --yes
```

The raw backup refuses to overwrite an existing file. Reset is an explicit destructive choice; export/backup first. Browser per-lesson reset and whole-browser reset also require confirmation. Completion is self-reported and does not certify a main lab or live skill.

## Generated chapters and manual Pages deployment

JSON is the sole author source. Run `python scripts/export_chapters.py --write` after lesson changes to regenerate `docs/index.md` and `docs/lessons/<id>.md`; commit those generated exports with their source change. Default `python scripts/export_chapters.py` and `check.py` reject stale exports instead of silently modifying them. Do not hand-author or repair teaching content in `docs/`.

`.github/workflows/pages.yml` is manual opt-in (`workflow_dispatch` on main), runs strict checks/export freshness, builds the same local reader and uploads only generated `site/`. It deploys through GitHub Pages with job-scoped pages/id-token permissions, never a personal host. Publication remains deferred until the coordinator creates/pushes the public repo, configures Settings → Pages → GitHub Actions and explicitly dispatches the workflow. The intended project URL is documented in README; the workflow's deployment output is the authority for a successful live URL. No Pages API setup or actual deployment was performed here.

The package metadata installs the `course` tooling only. The workbench relies on repository-root `data/`, `exercises/` and related artifacts; a standalone wheel is **not** a distribution of the full course. The supported learner path is the repository checkout or generated GitHub/Pages reading surfaces, not an advertised `pip install` shortcut.

The executable MCP subset is legacy **2025-11-25**, not the researched **2026-07-28** revision. Keep initialize-based test evidence labeled legacy; do not advertise latest-protocol execution or remote auth from it.

## Live adapters, licensing and publication

[PROVIDERS.md](PROVIDERS.md) is the single provider guide. It separates Anthropic native Claude, Vultr Messages-compatible **open models, not Claude**, generic chat compatibility and user-configured gateway identity. Text-only live adapters are opt-in and capped; real provider/model compatibility is unverified until exercised. Tools/cache/stream requests fail closed; no paid fallback, key dumping or private endpoint discovery.

Original work is MIT; third-party names/links retain their owners' rights. Recheck source support, exam effective dates and eligibility before readiness claims. Obtain independent final review of actual lessons/workbench as well as the platform. No repository creation, commit or push is performed by these tools, and this work remains unpublished until the coordinator explicitly authorizes it.
