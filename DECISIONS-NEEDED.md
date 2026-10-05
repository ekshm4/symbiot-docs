# Decisions needed from Ek

A section cannot be handed to a build agent while it relies on a Proposed decision (`00-foundation/definition-of-ready.md`). Accept, amend or reject each one below in `00-foundation/decisions-log.md`.

**8 Proposed decisions.** New ones from the rebuild are marked.

| Decision | Title | Blocks (sections and specs that rely on it) |
|---|---|---|
| D-071 | `symbiot status` and `doctor` ask the daemon over the socket | — |
| D-072 | How far to harden the `symbiotd` systemd unit | — |
| D-073 | The pipeline CPU budget is restated with encryption measured in it | — |
| D-074 | What the default event retention actually promises | — |
| D-075 | Blocking a program, not only an address | — |
| D-076 | What a blocked connection looks like to the application | — |
| D-077 | Drop `routes.method = icmp`; route probing is UDP only | — |
| D-078 | Does the gate's F2 clause require the Pi, or does S2's laptop result satisfy it? | — |

## Settled in the rebuild

| Decision | Status |
|---|---|
| D-044 — Documentation order: frontend → backend → agent | Accepted · 2026-09-29 |
| D-048 — Central manager, fleet management and clustering | Rejected · 2026-09-29 (reaffirms D-005) |
| D-049 — Warp Drive-style cloud sync of commands and notebooks | Rejected · 2026-09-29 |
| D-052 — Windows and macOS Agents | Deferred until after v1 |

## Suggested order

1. Platform and safety basics that most sections rely on: D-015 (platforms), D-017 (no unattended auto-response), D-030, D-032, D-042.
2. The App shape: D-021, D-022, D-025, D-026, D-041, D-043.
3. Network and privacy: D-028 (TLS interception) before the Deep Inspection Console; D-045 (route probing) after a privacy review.
4. Scope additions from the rebuild: D-046 (compliance), D-047 (cloud sources), D-050 (local saved commands), D-051 (tool coverage rule).

**Accept first:** the planning decisions from Wave 1 and Pass A shape everything else. They are D-059 (principle order), D-061 (scope frozen after testing), D-062 (persona), D-063 (increments; frontend → backend → agent), D-064 (phased scope; amends D-014), D-065 (spec library + increments) and D-066 (prompts folder).
