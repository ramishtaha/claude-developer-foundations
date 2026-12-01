# Changelog

## Unreleased — foundation and parallel course authoring

### Added
- Strict single-source lesson JSON contract, stdlib offline CLI, interactive quizzes, deterministic supplemental concept checks and local progress export/reset.
- Static no-CDN reader with a safe semantic Markdown subset, interruptible theory, course search, print, real authored question counters, self-reported checklists and a bounded resume cue.
- Full terminal reading path with explicit interactive prediction/hint/solution disclosure rather than automatic answer dumps.
- Text-only opt-in Anthropic native, Vultr Messages-compatible and generic OpenAI-compatible adapters with distinct labels and fail-closed capability gates.
- Python 3.11/3.12 CI, foundation/workbench test discovery, JavaScript tests and optional real-browser regression scripts.
- Deterministic GitHub-readable generated chapters under `docs/`, export-freshness checks, quiz-position/length audit, and manual opt-in GitHub Pages publication workflow (not deployed).
- Explicit MCP revision boundary: executed local teaching subset 2025-11-25, researched migration target 2026-07-28; no latest-protocol execution claim.
- Beginner quickstart, study/provider guides, planned exam mapping, security policy and original-content licensing.

### Fixed after independent foundation audit
- Invalid/unsupported/array-shaped browser progress is preserved; raw-byte backup and explicit confirmed reset are available, while automatic overwrites are blocked.
- Disabled storage reports session-only state rather than false successful saves.
- Skip-to-lesson focuses the current lesson without routing to the first.
- Malformed/unknown fragments are safe; rendering errors are distinct from data-fetch errors.
- Main workbench steps and expected observations are prominent; generic browser fixtures are supplemental only and never mark a main lab complete.
- Root documentation/research now falls within the publishable-text credential-pattern scan; it remains a heuristic, not a security certification.
- Corrupt CLI progress supports raw backup and explicitly confirmed recovery.

### Verification boundaries
- Initial foundation had 19 stdlib tests. Subsequent usability/audit changes increase the suite; use current check output and scratch proof report rather than treating the initial audit snapshot as verification of later files.
- No live paid inference, enrollment, commit, repository creation or publication is part of these changes.
- The 27-lesson/9-module/24-skill curriculum is the design target. Final authored-artifact coverage, complete workbench acceptance and real 27-lesson browser integration require separate verification after all contributors finish.
