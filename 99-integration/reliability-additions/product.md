# Product Spec: Reliability Additions

**Section:** 99-integration · **Spec:** reliability-additions
**Contracts:** tool-api@1.1.0, app-agent-protocol@1.0.0, event-schema@1.0.0, action-schema@1.0.0
**Decisions:** D-079

## Summary
Make selected reliability and recovery behavior measurable across the desktop, local Agent, direct OpenSSH connections, and local packaging.

## Problem
A successful-looking screen can hide dropped events, stale generations, incomplete scans, uncertain writes, or missing recovery evidence.

## Goals
- Make loss, freshness, completeness, and action outcomes explicit.
- Bound work and storage across restarts and hostile inputs.
- Keep recovery local, owner initiated, and compatible with standalone Agents.

## Non-goals
- A central manager, hosted trust service, public Agent listener, or automatic SSH trust changes.
- Changing the original 756/945 milestone.

## Behavior
1. The status view reports available per-stage admitted, rejected, queued, persisted, delivered, and dropped counts with units and source; unavailable counters are unknown. (P01)
2. Inventory snapshots publish an atomic generation and timestamp; interrupted refreshes keep the prior complete generation and mark it stale. (P02)
3. Scan jobs persist bounded progress and terminal state, resume idempotently, and never exceed configured item, time, or concurrency limits. (P03)
4. Offline content imports validate signature or explicit unverified status, schema, size, and version before atomically activating a generation; failure retains the prior generation of each kind. IOC and vulnerability feeds remain independently active, including after a failed import or migration from a legacy single-feed store. Imported IOC feeds can be compared with retained events in a bounded, read-only Rules preview, with provenance shown and no alert or assessment side effect. A bounded, read-only apt advisory preview compares complete saved package evidence with the active vulnerability feed. A human-started saved apt review pins package and feed generations, resumes after interruption, and reports findings or no listed findings without granting an assessment pass. Broader ecosystem coverage remains pending. (P04)
5. Replay of retained decoder fixtures is deterministic, bounded, and side-effect free. It uses the live alert detector for bounded correlation windows, reports complete or partial coverage, and changes no production state. (P05)
6. Configuration reads identify effective value origin; preview validates a generation-bound diff, redacts secrets, and does not write or apply it. (P06)
7. Connection health reports endpoint identity and host-key verification state; recovery never bypasses OpenSSH verification or accepts a changed key automatically. (P07)
8. Fresh installs send no desktop notices; enabled notices use generic locked-screen text and the digest only reads retained local alerts. (P08)
9. Evidence export includes only selected, redacted, bounded retained records and a manifest identifying omitted or unavailable evidence. (P09)
10. Backup is authenticated-encrypted using a separately entered portable passphrase; restore rehearsal validates before replacement and cannot silently duplicate Agent identity. (P10)
11. Protocol errors preserve existing JSON-RPC and typed error codes while classifying admission, known failure, or unknown outcome and offering bounded safe retry guidance. (P11)
12. Every new read or write tool has tests for authorized, denied, malformed, disconnected, and bounded-load cases; write denials prove no effect. (P12)
13. Every path that executes an action, including an auto-gated plan step, a confirmation, and an explicit retry, persists intent before the effect and observed result afterward. An unknown outcome remains visible after restart, is never automatically re-executed, and blocks every further step of that plan until inspected. Preview-only and confirmation-waiting plans create no action receipt. (P13)
14. A reported or detected file capture gap produces an explicit uncertain baseline, then a bounded rescan reconciles additions, changes, and removals without claiming uninterrupted observation. Automatic detection requires a file event source. (P14)
15. Assessments report source freshness, coverage, and incomplete evidence; unknown or interrupted checks never count as passing. (P15)
16. Docker watcher gaps are explicit and trigger bounded inventory reconciliation; unsupported runtimes and unavailable daemons remain unavailable, not empty. A human can stop either local watcher and delete its saved baseline. (P16)

## Plain-language layer
Show whether evidence is current, incomplete, or unknown and what safe next step is available. Never present unknown as clean.

## Technical layer
Generations are monotonic per Agent. Jobs, exports, replay, and reconciliation have explicit configured bounds. Errors retain numeric JSON-RPC codes and the existing data.code value.

## Tools
Only existing Tool API paths plus explicitly registered, actor-gated read tools; every new write follows plan and confirmation.

## Events and alerts produced
Pipeline loss, stale inventory, incomplete assessment, action outcome unknown, and watcher gap events use the existing event schema and are redacted before persistence.

## Config
Limits and notification preferences are typed, bounded, local, and disabled where stated on fresh installs.

## Security and privacy notes
P1, P2, P3, P5, P6, P9, P11, P12 apply. No secrets enter diagnostics, exports, notices, or logs.

## Open questions
None for selected behavior. Limits must be measured in implementation tests; comparison figures are not assumed budgets.

## Current implementation gaps
P14 supports bounded, local-human initiated metadata baselines for explicit file roots and recursive inotify monitoring. Startup downtime, event-queue overflow, root loss, and watcher-limit failures are surfaced; successful gap recovery is audited. It reads metadata only, never file contents, and reports whether watching is active. The Modules view can stop watching and delete the baseline after explicit confirmation. P16 supports bounded, sanitized container inventory from a local Docker Engine Unix socket and event-gap recovery. After a human starts an inventory, the Agent subscribes to the filtered local Docker container event stream and takes bounded snapshots at most once per second. Stream interruption marks the saved inventory uncertain; reconnect runs an audited reconciliation. Daemon unavailability remains distinct from an empty inventory. The Modules view can stop watching and delete the baseline after explicit confirmation. P08 uses Tauri native notification permission and delivery APIs in the desktop app; notices remain opt-in, generic, and disabled when OS permission is revoked. Browser preview uses the web notification API. P10 includes the retained App evidence bundle and a separate local Agent database backup. Machine configuration remains excluded. P04 validates offline IOC and vulnerability bundles and retains an independent active generation for each kind. The Rules replay preview consumes only the IOC generation, even after a vulnerability import, labels its verified or unverified provenance, and never creates alerts or assessment passes. Assessment status selects the active vulnerability generation and reports whether a saved review consumed it; it never counts an advisory review as a pass. Owner-configured Ed25519 signature verification is available for signed bundles; unsigned or untrusted bundles require an explicit unverified choice. The read-only apt advisory preview has no assessment effect. A separate human-started saved apt review uses the same bounded matching and records its exact source identities; incomplete, interrupted, stale, or missing evidence stays unknown. A limited read-only Linux configuration preview now checks 15 kernel and account-file settings with reasons and fixes, while Config Check remains unknown until the complete baseline and saved run exist. Broader vulnerability coverage remains pending. P05 runs correlation rules through the shared live/replay detector with retained event time, bounded inputs, and explicit applied or partial coverage. Invalid, oversized, or out-of-order timed events reduce coverage rather than silently claiming a complete replay. P13 returns an unknown outcome if the Agent cannot persist the post-effect result, and keeps service failures unknown instead of treating them as known failures. P12 now verifies operator and AI denials for all seven new write tools and desktop disconnect handling, while its full per-tool transport/load matrix remains pending.
