# Research pack

This directory contains the public-safe provenance and design inputs for `../COURSE-CONTRACT.md`. It does **not** contain implemented lessons, an official Anthropic course, copied exam questions, or evidence of a live API integration.

## Start here

1. **`EXAM-RESEARCH.md`** — the verified December 7 version boundary, exam-format changes, primary-source provenance, detailed scope comparison, implementation traps and limitations.
2. **`../COURSE-CONTRACT.md`** — the governing course scope: all 24 updated skills, proposed 9-module/27-lesson learning path, theory/lab authoring requirements, cumulative capstone and offline/live capability boundaries.
3. **`blueprint.json`** — machine-readable domain weights, named skills, course-local objective IDs, evidence requirements, supporting sources and proposed lesson mapping.
4. **`SOURCE-MANIFEST.md`** / **`source-manifest.json`** — all registered source URLs, actual page titles, access dates, objective mapping, brief evidence snippets, content hashes and limitations.
5. **`ledger.json`** — stable numbered citations used by the research and contract. Do not reset this ledger or renumber entries while documents cite it.
6. **`evidence/snippets.jsonl`** — short public-safe excerpts, not full copyrighted documents.
7. **`evidence/retrievals.json`** — raw/extracted-text SHA-256 values, resolved URLs and private-cache basenames.
8. **`verify_research.py`** / **`verification.json`** — runnable research/design checks and the recorded output. They do not run course lessons or live model evaluations.
9. **`pedagogy.md`** — reference-course structure and provider-boundary research, now using the same central ledger. Its original 28-entry bibliography is mapped in `source-manifest.json`, not numerically mixed with central IDs.
10. **`test_verify_research.py`** — offline positive/negative regression tests for provenance gates.
11. **`evidence/audit-fix-checks.json`** — actual regression/citation-check command results and tested-file hashes for the R1/R2 repair.

## Audit repair: consolidated pedagogy/provider provenance

The central ledger now includes the bodies cited by pedagogy, rather than only the earlier historical Vultr PDF and gateway landing page. Of the **28 original pedagogy references**, **5 reuse existing documentation snapshots** and **23 are newly retrieved**, plus **1 additional commit-pinned converter snapshot**. This produces **89 registered URLs**, **87 distinct canonical URL resources** (HTML/Markdown redirect aliases deduplicated) and **88 distinct raw-content hashes** (moving/pinned converter bytes match). These are different counts; none is a claim of 89 independently corroborating sources.

The Anthropic/MCP substantive-documentation metric is **45 distinct pages**; current Vultr compatibility references are separately classified provider documentation, not additional Anthropic exam authorities. The latest verifier computes all counts instead of relying on this prose. Full notebooks, trees, API schemas, documents and source code stay in the private scratch cache; only brief excerpts and hashes are public.

The inspected 9router branch is now cited at commit `971ae6389bbb9a0e19e6f099f5353cc8d30f86a6`, with full-file and excerpt hashes and exact line range. That binding proves what was statically read, not a deployed gateway, all translators or any future revision. Historical Vultr evidence remains explicitly historical; the contract now acknowledges both documented OpenAI-compatible chat and Anthropic-format Messages routes on **open models, not Claude**, and their stated parity limitations.

The verifier checks all three analytical documents' citation IDs, exact bibliography URLs and evidence, all 28 source mappings, required manifest metadata, sidecar consistency, and converter commit/hash/excerpt binding. It preserves the original 65 citation identities. No lesson, platform or capstone implementation was changed.

## Verify without credentials or network

From the repository root:

```bash
python research/verify_research.py
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s research -p 'test_verify_research.py' -v
```

This validates citation identities, evidence presence, hashes' format, version metadata, weights, task counts and proposed lesson coverage. It also checks that complete raw PDFs/HTML files have not entered the public research directory. Passing is a provenance/design consistency check, not proof that future lessons are implemented.

On the original research host, while the private cache still exists:

```bash
python research/verify_research.py \
  --raw-dir /root/.hermes/cache/scratch/claude-course-research \
  --output research/verification.json
```

The additional option checks actual downloaded source bytes, extracted-text hashes, every published excerpt against its retrieved text, and each official skill heading against the governing exam PDF. The scratch cache is ephemeral and intentionally outside the public repository. It can be pruned by the host; the source URLs, dates and hashes remain here for independent re-retrieval.

## Evidence and publication policy

- Raw complete PDFs, HTML and API-documentation exports stay outside the public repository.
- `research/evidence/` contains only metadata and short excerpts. No complete official exam guide, gated Academy lesson, paid video transcript or third-party assessment was imported here.
- Official exam scope and technical behavior come from primary documents; the secondary discovery article is labeled discovery-only.
- Ed Donner repositories were inspected only for public organization and learning workflow. Their source code, lesson prose, notebooks, project data and exam questions were not adapted.
- Redirected HTML Agent SDK pages and their canonical Markdown pages retain separate ledger identities, but aliases are excluded from the distinct substantive-doc count.
- A source with a URL is not automatically evidence of a supported capability. Provider/model compatibility remains unverified until a real, separately authorized probe exercises it.

## Retrieval method and known limitations

The research used public web search/extraction to discover sources, then downloaded source bodies directly with HTTP requests. PDFs were text-extracted privately; documentation Markdown endpoints were used where available. Each URL was registered in the task-local citation ledger before source-based prose was written. Evidence excerpts were checked by the citation ledger's verbatim-quote validator before publication.

One initially guessed Vultr documentation path returned 404; the official product PDF was retrieved instead and is marked historical. An initial HTML extractor selected a nested FAQ article, and one response used an incorrect character encoding; both extraction issues were corrected and the affected public text was re-retrieved. Early incomplete evidence fragments were replaced by the current validated excerpts. Failed URL attempts are retained in the machine-readable manifest. These retrieval issues are not described as failures of any provider's API.

Citation checks were also run with the grounded-citations ledger tool, including its evidence gate. Warnings about registered-but-unused sources in a specific draft are expected: navigation indexes, aliases and broader preparation resources remain in the manifest even when that draft does not cite them. No invented citation IDs are accepted.

Revalidation before a future course release should preserve the historical snapshot and add a new effective-dated source record if a guide changes. Recheck exact model identifiers, SDK/API/protocol revisions, pricing and beta availability before authoring tested live examples. Do not assume a new product feature belongs to the exam unless the governing blueprint supports it.

## Not verified here

Personal exam eligibility and partner-domain status; booking availability, discounts, taxes or accommodations; model quality, latency or spend; Anthropic/Vultr/9router live feature parity; current installed MCP SDK compatibility; every Claude Code UI surface; course lesson implementation; public GitHub publication.
