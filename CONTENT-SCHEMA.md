# Lesson content contract (v1)

The **single authoring source** is UTF-8 `lessons/<id>/lesson.json` (one JSON object; no duplicate keys). Do not create a second Markdown source: Markdown is embedded in JSON strings. The Python validator is normative (`src/course/content.py`); this contract is shared by CLI and generated static reader. No lesson count is promised by the platform.

All keys below are required. Unknown keys are rejected at every level. Nonempty means non-whitespace. IDs match `[a-z0-9]+(?:-[a-z0-9]+)*`. Strings are plain text unless explicitly called Markdown. The reader renders a deliberately small **safe Markdown subset** locally: headings, paragraphs, inline/fenced code, emphasis, flat lists, blockquotes, pipe tables, HTTPS links and `[label][source-id]` links resolved from `sources`. Raw HTML and unsupported syntax remain inert text; images, arbitrary protocols and credential-bearing links are not activated. There is no external CDN. Theory is divided at authored headings/whole blocks into up to three disclosures without deleting content, and is searchable/printable.

| Field | Type and rules |
|---|---|
| `id` | ID, exactly the containing directory name |
| `title`, `module` | nonempty strings; module is a human-readable label |
| `estimated_minutes` | integer 1–480 (not boolean) |
| `objectives` | nonempty array of nonempty strings |
| `prerequisites` | array of lesson IDs; may be empty; all must exist in the finished course |
| `theory_markdown` | nonempty string of deep original written theory; no arbitrary minimum word count |
| `mental_model`, `worked_example` | nonempty Markdown strings |
| `prediction` | object with nonempty `prompt`, `answer`, `explanation` strings |
| `exercises` | nonempty array of objects: nonempty `prompt`, `solution`, `explanation` strings and `hints` (nonempty array of nonempty strings) |
| `quiz` | nonempty array of question objects, defined below |
| `lab` | offline lab object, defined below |
| `retrieval_prompts`, `completion_checklist` | each a nonempty array of nonempty strings |
| `sources` | nonempty array of `{id, url, title}`; id is an ID unique within the lesson, url is an absolute HTTPS URL with no credentials, title nonempty |
| `next` | lesson ID or JSON null at the end; must exist when not null |

Quiz question: exactly `id` (ID unique within the lesson), `stem` (nonempty string), `options` (array of 2–8 distinct nonempty strings), `correct` (nonempty array of distinct zero-based integer option indices), `explanation` (nonempty string), `distractor_explanations` (array of strings, exactly one per option). Use an empty string for a correct option's distractor explanation; a wrong option requires a nonempty explanation. Multi-select is supported. CLI accepts comma-separated **one-based** selections and shows answers only after submission; JSON indices remain zero-based.

Lab: exactly `{kind, lab_id, steps, expected_observation, transfer_note}`. `kind` must equal `offline`; `lab_id` selects a **supplemental browser concept check** below, not the main lab engine. `steps` is a nonempty array of nonempty Markdown strings specifying the **main specialized lab**: include directory, exact commands such as `PYTHONPATH=src python -m workbench lab XX --variant baseline` / `--variant perturbed`, changed-evidence reasoning, checkpoints and recovery. `expected_observation` and `transfer_note` are nonempty Markdown strings, prominently visible in the reader. The specialized `workbench/` implementation is hand-authored Python, separately tested—not executable content embedded in JSON. A deterministic authored transcript is **not an API response or proof of real model behavior**. Written commands may appear as inert instructional text but the reader and course fixture runner never execute content/model strings. Running a supplemental check does not complete or verify the main lab.

Supported fixture IDs (authors choose the closest teaching affordance):
- `message-boundary`: vary `--variant baseline|perturbed`; instruction-like text inside a quoted document stays untrusted data. A fixed transcript labels the trust boundary; no model classification occurs.
- `tool-allowlist`: vary `--variant baseline|perturbed`; a fixed proposed tool name is respectively allowed or denied by exact allowlist lookup; no command executes.
- `budget-cap`: vary `--variant baseline|perturbed`; static requested output tokens are respectively within or over a hard application cap; arithmetic policy simulation, not billing prediction.
- `evidence-check`: vary `--variant baseline|perturbed`; fixed evidence respectively supplies or lacks a requested fact; the authored transcript changes from cited answer to abstention, not model inference.

Each fixture prints both its inputs/decision and a simulated transcript. Both variants are available in the browser. Authors must ask learners to predict the perturbation and explain what real-world assumptions the fixture simplifies in `transfer_note`.

Course-level validation checks unique lesson IDs, unique quiz/exercise prompts, existing references, and prerequisite acyclicity. Source URLs are syntax-validated offline; link currency and factual support require independent editorial research. Empty lesson trees validate only with explicit `--allow-empty` during foundation development; release checks reject an empty course.

## Author handoff

Write theory with three meaningful `##` headings (mechanism/data flow, choices/counterexamples, failure/transfer is one option) to get deliberate interruptible chunks. Keep fences closed and whole. Additional sections remain preserved and grouped; no renderer truncation substitutes for editorial depth. For hand-authored steps, fenced code and inline code improve command readability; no script is executed by the reader.

Write only your assigned `lessons/<id>/lesson.json` files, then run `PYTHONPATH=src python -m course validate`. No supplemental Markdown filename fields, `content` aliases, `correct_indices`, arbitrary lab IDs, or extra metadata keys. The intended answer-key field is exactly **`correct`**. `distractor_explanations` is an **array aligned with options**, not a map. There is no optional per-lesson executable code.
