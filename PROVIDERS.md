# Provider, format and model identity are different things

**Research snapshot: December 1, 2026.** Documentation-backed descriptions below are not live probe results. No Anthropic, Vultr or 9router provider request was run to verify this course. The default course, workbench and reader run offline; a local fixture cannot establish provider parity.

## Five questions before choosing a route

1. **Who receives the prompt?** Provider or user-configured gateway.
2. **Which wire format?** Native Messages, Messages-compatible translation, or chat completions.
3. **Which actual model?** Record requested ID separately from actual/unknown serving identity. A gateway alias is not evidence that Claude served it.
4. **Which semantic capability?** Text, client tools, hosted tools, strict schema, stream events, native caching, etc. are separate checks.
5. **What was observed?** A documentation claim, a deterministic wire fixture and a real provider test are different evidence classes.

## Routes and identity

| Profile | Route shape | Identity and documentary limits | This adapter |
|---|---|---|---|
| `anthropic` | Anthropic native `/v1/messages` | Claude when the selected model/account actually supports it; native features still vary by model | Text-only request/parser implemented; live unverified |
| `vultr-messages` | User-selected HTTPS API root plus `/messages` (normally root ends `/v1`) | Vultr documents Anthropic-format Messages over **open models, not Claude**; internal translation is explicit | Text-only request/parser implemented; live unverified |
| `openai-compatible` | User-selected HTTPS API root plus `/chat/completions` | Vultr documents an OpenAI/OpenRouter-shaped chat route. A 9router gateway may translate/fallback to a chosen upstream. Format does not establish model identity | Text-only request/parser implemented; live unverified |

Vultr is **not OpenAI-only**. Its current documentation describes Messages typed blocks, client tools, streaming and model-dependent thinking. It also states important gaps: automatic caching ignores `cache_control`; no Anthropic token-counting route, Anthropic server tools or provider-managed MCP connector. A model alias containing `claude-code` does not make the open model Claude. Do not infer native strict-output, signature, citation, Files, batch or cache semantics from SDK compatibility.

9router is an optional gateway, not a provider certification. Use only your own lawfully obtained access and your chosen base URL; pin its version/upstream, disable silent fallback when evaluating, and probe exact semantics. No personal deployment or endpoint is embedded in this repository. The public project's translation code is evidence that translation exists, not proof of semantic equivalence or a claim of free/unlimited service.

Anthropic also documents its **own OpenAI SDK compatibility layer** with limitations, including ignored tool `strict`, message hoisting and unavailable prompt-cache controls. Even a native upstream is not an excuse to equate the two formats.

## Implemented capability matrix

This describes **this repository's narrow adapter**, not everything the services offer. Each row requires the user to select a real model ID. All real provider/model behavior remains **unverified**.

| Profile / user-selected model | Text construction/parser | Client tool rounds | Streaming | Strict schema | Usage/billing | Native cache | Batch | Native citations | Files/vision | Thinking |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic / YOUR_MODEL_ID | Supported offline; live unverified | Unsupported | Unsupported | Unsupported | Not normalized; unverified | Unsupported | Unsupported | Unsupported | Unsupported | Unsupported |
| Vultr Messages / YOUR_OPEN_MODEL_ID | Supported offline; live unverified | Unsupported | Unsupported | Unsupported | Not normalized; unverified | Unsupported | Unsupported | Unsupported | Unsupported | Unsupported |
| Compatible Vultr or gateway / YOUR_MODEL_ID | Supported offline; live unverified | Unsupported | Unsupported | Unsupported | Not normalized; unverified | Unsupported | Unsupported | Unsupported | Unsupported | Unsupported |

Tools/cache/stream requests explicitly fail closed. Other unsupported features have no adapter request surface. Returned non-text/tool-call blocks are rejected, not executed. This intentionally does not satisfy every native-feature lesson: those lessons use labeled offline protocol exercises or a separately authorized native integration. No silent “please output JSON” downgrade is named constrained decoding.

## Configure privately; never dump keys

`PYTHONPATH=src python -m course.live` prints offline mode and sends nothing. `--live` is required for a request and is consent to a possible charge. Set secrets locally with your own secret manager/private shell, never in lesson JSON, source, command arguments, browser storage or chat. This tool does not read `.env` files.

| Profile | Environment supplied by the learner | Authentication |
|---|---|---|
| Anthropic | `ANTHROPIC_API_KEY` | Native `x-api-key`; fixed official endpoint |
| Vultr Messages | `COURSE_API_KEY`, `COURSE_API_BASE_URL` | `x-api-key` and `anthropic-version`, per Vultr compatibility docs |
| OpenAI-compatible | `COURSE_API_KEY`, `COURSE_API_BASE_URL` | Bearer header |

For **this stdlib adapter**, compatible `COURSE_API_BASE_URL` includes the API prefix, e.g. the public Vultr root `https://api.vultrinference.com/v1`, or your own chosen public HTTPS gateway root. It is not the full endpoint. **Unlike Anthropic's SDK**, this adapter does not add `/v1`: do not copy the SDK's host-only base URL blindly. There is no guessed gateway default or private-infrastructure example.

After setting the appropriate variables privately and choosing a model your account actually provides:

```sh
# Native Claude track; no request unless --live is explicitly supplied.
PYTHONPATH=src python -m course.live --live --provider anthropic --model YOUR_MODEL_ID --prompt-file your-nonsensitive-prompt.txt --max-tokens 256 --timeout 15
# Vultr open-model track, Messages-compatible wire format—not Claude.
PYTHONPATH=src python -m course.live --live --provider vultr-messages --model YOUR_OPEN_MODEL_ID --prompt-file your-nonsensitive-prompt.txt --max-tokens 256 --timeout 15
# Generic chat route, including a user-configured Vultr or 9router endpoint.
PYTHONPATH=src python -m course.live --live --provider openai-compatible --model YOUR_MODEL_ID --prompt-file your-nonsensitive-prompt.txt --max-tokens 256 --timeout 15
```

No live command above was executed during course construction. The tool displays destination, requested model, protocol and caps before sending. It cannot prove the actual serving model from its text-only output; that field is labeled unverified. Do not send employer/customer data to complete a lesson.

## Hard application bounds, not a dollar guarantee

One request, zero retries; at most 16000 UTF-8 prompt bytes, 4096 requested output tokens, 1 MiB response and 30 seconds wall time. Defaults are smaller (256 tokens, 15 seconds). Redirects and inherited proxy configuration are disabled. Public HTTPS and no URL credentials/query/fragment are required for configured endpoints; obvious private literal addresses are rejected. This is **not** a hosted SSRF/DNS-rebinding boundary.

A timeout stops the local worker, not necessarily provider processing or charges. Reasoning/input tokens may affect billing; unknown pricing prevents a hard monetary guarantee. Use provider-side quotas, inspect provider usage before manually retrying, and never rely on a timeout refund. Some models reject `max_tokens`; this adapter fails instead of guessing a replacement. There is no automatic fallback or second provider call. See [SECURITY.md](SECURITY.md).

## Documentary sources and rechecks

- [Vultr SDKs and compatibility](https://api.vultrinference.com/docs/get-started/sdks.md)
- [Vultr Create Message](https://api.vultrinference.com/docs/reference/create-message.md)
- [Vultr Claude Code workflow: model identity caveat](https://api.vultrinference.com/docs/workflows/claude-code.md)
- [Vultr limits](https://api.vultrinference.com/docs/concepts/limits.md) and [reasoning](https://api.vultrinference.com/docs/concepts/reasoning.md)
- [Anthropic OpenAI compatibility](https://platform.claude.com/docs/en/api/openai-sdk)
- [Anthropic tool execution boundaries](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
- [Public 9router source](https://github.com/decolua/9router)
- [Research rationale and source notes](research/pedagogy.md)

Recheck exact provider/model/version/date before a future live demonstration. Never turn a source inspection or synthetic wire response into a claim that a particular deployment was tested.
