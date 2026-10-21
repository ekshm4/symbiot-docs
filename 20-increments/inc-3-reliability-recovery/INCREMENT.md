# Increment 3 — Reliability and recovery

**Status:** Active additive increment · selected by D-079. Tracked independently from the original 756/945 milestone.

**Target:** Add pipeline evidence, safe configuration and protocol boundaries, reliable offline processing, honest action outcomes, and local recovery while preserving Symbiot's existing local-first architecture. This increment does not add a central manager and does not change the separate 756/945 completion milestone.

## Selected items

| Phase | IDs | Scope | Gate |
|---|---|---|---|
| A — evidence and safeguards | P01, P06, P07 diagnostics, P11, P12 | Pipeline health, generation-bound configuration previews, connection identity diagnostics, bounded errors, permission/failure tests | Injected losses are attributable by stage; secrets stay redacted; errors never claim unknown writes succeeded; deny tests pass for every added tool. |
| B — reliable processing | P02–P05, P13–P16 | Inventory/content generations, durable read-only jobs, offline replay, action receipts, file and Docker gap reconciliation, honest assessment freshness | Restart, interruption, stale data, disk-full, revoked access, and duplicate-event fixtures yield explicit states without false success or destructive retries. |
| C — local delivery and recovery | P07 recovery, P08–P10 | Owner-confirmed identity renewal, local OS notices, selected evidence exports, encrypted backup/restore rehearsal | Fresh installs send no notices; exports pass secret-canary checks; backup corruption/missing key/interrupted restore leave prior data recoverable. |

## Pulled behavior

| Spec | Behaviors |
|---|---|
| `99-integration/reliability-additions` | 1-16 |

## Architecture and safety boundaries

- The frontend uses the existing App and real Agent/client data. The Agent stays independently installable; remote desktop connections retain the existing OpenSSH fixed stdio relay and host-key policy.
- Use additive, version-negotiated Tool API and storage changes. Preserve base JSON-RPC error codes for older clients. No schema migration may drop existing evidence or identity.
- Scans and replay are bounded, local, and side-effect free. Durable admission is a write and follows the existing confirmation/audit contract.
- Action reconciliation records intent and observed outcome. It never repeats an uncertain destructive effect.
- Local notices are generic on locked screens; evidence export is explicitly selected and redacted; restore requires local CLI consent and a separately entered portable passphrase.
- New product behavior IDs are assigned in their owning specs and pulled here exactly once. Existing behavior IDs remain untouched.

## Build order and acceptance

Inside each phase, deliver frontend → backend → Agent → integration. Step 0 adds failure fixtures and schemas before UI or code. Every selected behavior must have one named test in its technical spec. The increment is releasable only after normal cargo, frontend, package, and end-to-end checks pass, plus the failure gates above.

## Scope accounting

Track this increment's behavior count separately from the 756/945 milestone in symbiot-gpt/docs/BUILD-TO-80.md. The 80% claim still requires 756 current passing behaviors from the original denominator; completion of this increment cannot substitute for missing evidence in that catalog.
