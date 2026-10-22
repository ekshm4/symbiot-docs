# Tech Spec: Model Settings

**Product spec:** [product.md](product.md)
**Mode:** greenfield
**Code researched at:** n/a (greenfield)

## Context
Settings panel registered via FeatureModule.

## Target layout
- `app/src/features/ai/settings/` — —

## Proposed changes
### 1. Provider forms
—

### 2. Routes UI
—

### 3. Desktop credential state
The current `SettingsPanel` stores an endpoint key through `credential_set` and retains only `credentialStored` in local settings. On load it checks `credential_has` and displays saved/missing/keyring-unavailable states. Discovery and chat pass the endpoint ID, not the key, to the desktop request command. Clearing or replacing settings deletes matching saved entries. Browser preview keeps keys only in memory.

## Data and contracts
Types from `app/src/contracts/` (generated from 00-foundation contracts); this spec adds no shared types.

## Testing
Tests use `app/src/testkit` fakes, `mock-agent` and `mock-llm` (never a real Agent or model). Types: `component` = Vitest + React Testing Library, `unit` = Vitest or `cargo test`, `e2e` = Playwright against the built App + mocks, `visual` = Playwright screenshot compare.

| Behavior # | Test name | Type |
|---|---|---|
| 1 | `presets` | component |
| 2 | `test_connection` | component |
| 3 | `role_rows` | component |
| 4 | `remove_last_model` | component |
| 5 | `key_survives_settings_reload` | component |

## Rollout / migration
None — new code.
