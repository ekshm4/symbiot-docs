# Tech Spec: LLM Providers

**Product spec:** [product.md](product.md)
**Mode:** greenfield
**Code researched at:** n/a (greenfield)

## Context
Rust adapters with `reqwest` (rustls) + SSE parsing.

## Target layout
- `app/src-tauri/src/ai/providers/openai_compat.rs` — —
- `app/src-tauri/src/ai/providers/anthropic.rs` — —
- `app/src-tauri/src/ai/providers/google.rs` — —
- `app/src-tauri/src/ai/providers/mod.rs` — trait + registry

## Proposed changes
### 1. Trait + registry
—

### 2. Adapters
Tested against mock-llm endpoints.

### 3. Keyring
The current Linux desktop implementation uses `app/src-tauri/src/credentials.rs` and the freedesktop Secret Service D-Bus API. `credential_set`, `credential_has`, and `credential_delete` are bounded Tauri commands. Each item has application/purpose/endpoint attributes and stores a secret payload bound to the normalized base URL and provider kind. The webview persists only `credentialStored`; `endpoint_request` resolves the key inside Rust immediately before the network request. If the key is absent, locked, or bound to another URL/type, the command returns a plain recovery error. Do not fall back to a key value from settings or an export. Browser preview remains session-only.

Keyring service availability requires a logged-in desktop session with an unlocked default collection. Saving a key must report failure if that condition is not met.

## Data and contracts
Types from `app/src/contracts/` (generated from 00-foundation contracts); this spec adds no shared types.

## Testing
Tests use `app/src/testkit` fakes, `mock-agent` and `mock-llm` (never a real Agent or model). Types: `component` = Vitest + React Testing Library, `unit` = Vitest or `cargo test`, `e2e` = Playwright against the built App + mocks, `visual` = Playwright screenshot compare.

| Behavior # | Test name | Type |
|---|---|---|
| 1 | `three_adapters` | component |
| 2 | `locality_rules` | unit |
| 3 | `keys_in_keyring`, `key_survives_settings_reload`, `key_bound_to_target` | component + unit |
| 4 | `tool_translation` | component |
| 5 | `error_mapping` | component |

## Rollout / migration
None — new code.
