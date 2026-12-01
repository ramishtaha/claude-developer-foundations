# Study guide: one useful decision at a time

## Start with the small finish line

You do not need to complete a chapter before you can make progress. Choose one lane:

| Lane | A sensible finish line | What it does not mean |
|---|---|---|
| Five-minute re-entry | Read one outcome, predict one result, inspect one trace, save a next action | The entire chapter is a five-minute task |
| Core mission, roughly 15–25 minutes | Run the main lab baseline, change one input, explain the evidence | Every learner finishes within a timer |
| Deep chapter | Read three theory chunks, work examples, attempt exercises and retrieve from memory | A mandatory daily workload |

The lesson's full `estimated_minutes` is the author's estimate for deeper reading and practice, not a deadline. Skip optional depth now and return later. Modules are dependencies and navigation, not calendar weeks. There are no streaks, missed-day penalties, catch-up queues or compulsory celebrations. These choices support re-entry; they are not medical advice or a claim of clinically proven learning outcomes.

## A mission loop that produces evidence

1. **Orient.** State the visible outcome and prerequisites. If JSON, HTTP or Python syntax is unfamiliar, read the inline primer in the lesson before running a larger example.
2. **Predict.** Write one expected observation before you click or run. “I expect a denied action because the application allowlist excludes it” is more useful than a guess about the assistant's exact wording.
3. **Act.** Follow the **Main lab — specialized workbench** steps, from the specified directory. These are real deterministic code exercises using fictional data, not a connection to Claude.
4. **Inspect.** Compare the result with the stated expected observations. A failure is information: distinguish wrong input, integration bug, policy rejection and incomplete output before retrying.
5. **Explain.** Name the invariant and the nearest plausible alternative. Explain what changed condition would make that alternative appropriate.
6. **Perturb.** Run the changed case. Same input except for one meaningful boundary makes the reason easier to see.
7. **Transfer.** Attempt the independent exercise before revealing the solution. Make a short exit artifact: a test result, annotated trace or decision record.

A supplemental browser concept check can supply a quick first prediction. It does **not** run the specialized workbench, assess your code or complete the main lab. A passing fixture also does not establish live model quality, native API behavior, remote OAuth, hosted execution or a safe production deployment.

## Read depth without losing your place

Theory is divided into up to three block-preserving disclosures. Authored headings, paragraphs, lists, code and links are rendered locally; raw HTML stays inert. Open one chunk at a time, or use **Expand all theory**. Course search includes closed theory, exercises and lab steps; selecting a match opens that lesson. **Print this chapter** includes all theory chunks. Hints and solutions remain concealed in print unless you opened them.

Use Tab to reach controls, Enter/Space to open a disclosure, labeled checkboxes to select quiz answers, and explicit Submit to receive feedback. Skip to lesson focuses the currently displayed lesson without changing its route. Hints and solutions are learner-controlled, not behind timers. Source links are optional verification, not a replacement for the course's explanation.

## Use help deliberately

Try an explanation first, then request the next hint. Some lessons provide several hints; their actual authored count is authoritative. Ask: what evidence did the hint point to that I had missed? Opening a solution is a normal learning action, not a failure—but a later unaided changed case is stronger evidence of understanding than a completed checkbox.

For a terminal-only session, `course read LESSON_ID --interactive` accepts:

- `predict`: reveal the prediction's answer and explanation;
- `hint N`: reveal the next hint for exercise N;
- `solution N`: deliberately reveal its full solution and explanation;
- `quit`: close without automatically displaying anything else.

Use the `PYTHONPATH=src python -m course` prefix from the README if the package is not installed. Default `read` is noninteractive and does not dump hints or answers. Quizzes reveal answers only after a valid submission; local counters use actual authored questions, not an advertised total.

## Stop and resume without reconstruction

A good stop note is concrete: “Baseline passed. Next: run the perturbed case and inspect `tool_use_id`.” Use **Save five-minute checkpoint**, or keep that note in your own text file. Reveals and submitted quizzes save a meaningful action cue; the desk offers a Resume link. It does not preserve arbitrary text drafts, terminal state, open code editors or your entire mental context.

Browser and CLI progress are separate and local. Export before clearing site data, changing origins/ports or resetting. You can reset one browser lesson without clearing all others. A self-reported completion flag is a convenience, not proof that terminal work happened. If progress is invalid, save its original-byte backup before explicitly resetting; automatic saves stay blocked. If storage is disabled, the page remains usable with session-only progress and an export warning.

## Readiness is broader than quiz scores

For each skill, can you **explain**, **build**, **debug**, **evaluate** and **operate safely** on an unfamiliar case? Keep offline engineering evidence, native-concept understanding and live-provider verification separate. A live extension is optional and may be unavailable; never fabricate a result to fill the gap.

Use [EXAM-COVERAGE.md](EXAM-COVERAGE.md) to identify intended task coverage, but treat planned mappings as planned until artifacts are inspected. The updated exam is a separate proctored credential. No course score, number of completed lessons or amount of study time proves eligibility or a pass. Recheck effective-dated official sources before booking.
