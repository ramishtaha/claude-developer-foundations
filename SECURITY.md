# Security policy

## Boundaries

The default CLI, tests and static reader require no credentials or paid service. Fixtures are deterministic simulations; their transcripts do not establish real model behavior or production safety. Authored lesson strings and model output are data, never shell commands. The reader uses text nodes, no HTML injection, no CDN, and a restrictive Content Security Policy. It is a local study application, not a multi-user server.

Run `python -m http.server --bind 127.0.0.1 --directory site 8000` after building; do not expose the development server to the network. Do not serve the repository root: it could contain local files or credentials.

## Optional live request

`python -m course.live` stays offline unless `--live` is explicitly supplied. Native Anthropic Messages, Vultr Messages-compatible and OpenAI-compatible chat completions have distinct provider/profile labels. Vultr's documented Messages format runs open models, **not Claude**; shape and model identity are separate. See [PROVIDERS.md](PROVIDERS.md). This deliberately small adapter supports text only. It does **not** implement tools, streaming, prompt cache, batch, native citations, files/vision, thinking, structured-output enforcement, or an Agent SDK. Those capability requests are rejected, not emulated. Model compatibility and provider transport remain **unverified until actually exercised by the user**.

Keys come only from the user's environment: `ANTHROPIC_API_KEY` for native; `COURSE_API_KEY` and `COURSE_API_BASE_URL` for a compatible route. Never paste keys into chat, lesson JSON, prompt files, git, browser storage or command arguments. Export them in a private shell using your own secret manager. There is no `.env` loader or personal endpoint default. No external provider API requests run in checks or CI; transport tests use an owned, ephemeral loopback HTTP fixture with disposable credentials. The API worker ignores machine proxy settings, follows no redirects, requires HTTPS, and limits the response to 1 MiB. Compatible URL validation rejects obvious private literal addresses; it is **not a DNS-rebinding/SSRF defense for a hosted service**. Never take endpoint configuration from an untrusted remote user.

Hard caps: 16000 UTF-8 prompt bytes, 4096 requested output tokens, one request, zero retries, 30-second maximum total request wall time. These are application limits, **not a monetary spending guarantee**: providers may charge for input, reasoning or a request that times out. A timeout kills the local worker, not necessarily the provider's inference. Use provider-side quotas and check usage before manually retrying. No automatic fallback or silent provider switch. Raw server errors and key-bearing headers are not printed. Returned text is JSON-escaped and labeled untrusted, never executed.

Browser progress and CLI progress are separate local convenience stores. Invalid/unsupported browser bytes are retained for raw backup, and saving is blocked until an explicitly confirmed reset; disabled storage never reports a successful save. CLI raw backup bypasses parsing and refuses an existing destination. Browser per-lesson and global resets require confirmation. No arbitrary learner text drafts or cloud sync are stored. Export files may include your learning activity; do not commit them. Do not enter sensitive personal data in exercises. Static source includes answer keys by design: this is self-study, not a secure exam system.

## Reporting

Do not disclose credentials or working exploit details in a public issue. If the published repository has private vulnerability reporting enabled, use its Security tab; otherwise request a private reporting channel from the maintainer without posting the sensitive material. No private contact endpoint is included here. For accidental key exposure, revoke/rotate first; deleting a file or commit is insufficient.

Supported state: current main only; no guarantee of third-party service uptime or future model compatibility. Independence: this repository is not endorsed by Anthropic and does not contain official exam questions.
