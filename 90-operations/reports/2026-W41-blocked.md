# Blocked work — 2026-W41 (Monday 2026-10-05)

Ops Agent **T4** (`prompts/ops/T4-blocked-digest.md`). Read-only; nothing here is
decided. **8 Proposed decisions** and **31 `NEEDS EK` markers** on 30 lines in 18
files. No increment is active, so nothing is blocked on the build — everything
below blocks the **validation gate** (`10-discovery/VALIDATION-PLAN.md` §4,
D-061).

## The three to settle this week

**1. D-078 — does the gate's F2 clause require a Pi?** This is the only item that
blocks the *gate itself*. §1 requires "S1, S2, S3 and S10 pass" and §4 requires
"F1–F3 + F10 pass"; S2 is graded **partial** because its own mark says "laptop
and Pi" and there is no Pi. The mark cannot be reworded now — §1 says "Never move
a pass mark after seeing the result" — so the gate is either held for hardware or
the clause is decided against in the open. **Answer it together with the owner
call already sitting in `FEASIBILITY-SPIKES.md` §3.2 line 625** ("supply a Pi 4,
or drop aarch64 from D-015 for v1"): these are one decision with two
consequences, and answering them apart risks D-015 promising a platform the gate
has excused. What is at stake is not whether capture works — it does, at 1.02% of
one core with zero drops under a 50k/s flood — but that the same code is
unmeasured on a Cortex-A72, where S9's 3.34× scoring margin meets a slowdown
commonly measured at 4–6×.

**2. The §1 pass marks, and they must be set before any interview.** `NEEDS EK` at
`VALIDATION-PLAN.md:13`: "are proposals: **NEEDS EK** to accept or change them
before testing starts." The same rule that blocks D-078 applies here with the
clock running the other way: once a round is run, its mark can no longer be
moved. **The feasibility marks can no longer be set honestly — those results are
in** — but H1–H12 have no results yet, so accepting or changing them now is still
clean. Every week this waits is a week the value and usability tracks cannot
start, and they are the two that have never started.

**3. The charter-user inputs, because recruiting has the longest lead time.** H11
is a named gate clause with a kill signal (`< 5` recruits), and its mark allows
**3 weeks** to find 8 people. Three markers block the screener going out:
`CHARTER-USERS.md:35` (thank-you price), `:88` (market focus — global, East
African, or both), `:99` (where to look — names). Nothing else on this list has a
three-week tail, so this is the one to start even if it is answered roughly.

## Proposed decisions

Reference counts are uniform (each appears in `FEASIBILITY-SPIKES.md` and the
generated `DECISIONS-NEEDED.md`), so these are ordered by **what they block**, not
by how often they are cited.

| Decision | Blocks | Spec it changes |
|---|---|---|
| **D-078** | the validation gate's feasibility arm, so D-061's scope freeze | none yet — it is a gate question |
| **D-073** | the pipeline CPU budget; encryption at rest cannot fit the budget at any setting, so a measured number must replace it | `performance-budget`, `encrypted-storage` |
| **D-074** | what retention promises: 5 GB of events is **5.5 hours**, not 30 days — the two halves of the default are ~130× apart | `storage-and-retention` |
| **D-071** | `symbiot status`/`doctor` report "not protecting" to any non-root user — a would-be shipping bug | `03-agent/13-cli-and-packaging/install-and-service` |
| **D-076** | a blocked connection currently **hangs** indistinguishably from a timeout | `03-agent/08-response-modules/response` |
| **D-075** | blocking a program rather than only an address (measured working, inherited by children) | `03-agent/08-response-modules/response` |
| **D-072** | how far to harden the unit; `systemd-analyze` rates it **7.9 EXPOSED** with 8 directives unused | `03-agent/13-cli-and-packaging/install-and-service` |
| **D-077** | drop `routes.method = icmp`; Debian refuses ICMP datagram sockets to every uid | `process-and-privileges`, `hop-path-routes` |

## `NEEDS EK` markers — 12 of 31 are three questions

Answering three things clears nearly half the markers:

- **Weekly hours — 8 markers, one answer.** `00-foundation/BUILD-PLAN.md:58`,
  `10-discovery/FEASIBILITY-SPIKES.md:72`,
  `10-discovery/OPPORTUNITY-ASSESSMENT.md:209`,
  `10-discovery/VALIDATION-PLAN.md:44`, `20-increments/README.md:28`, and the
  time box line in all three of `20-increments/inc-0-walking-skeleton/`,
  `inc-1-see/` and `inc-2-stop-and-server/INCREMENT.md:4`. Every time box in the
  plan is derived from it, so all of them are provisional until it is answered.
- **First market focus — 2 markers.** `10-discovery/CHARTER-USERS.md:88` ("both
  global and East African users") and `10-discovery/OPPORTUNITY-ASSESSMENT.md:52`
  ("first market focus. Options:").
- **The charter thank-you offer — 2 markers.** `10-discovery/CHARTER-USERS.md:35`
  and `10-discovery/templates/charter-agreement.md:17`.

The rest, one answer each:

| Marker | Waits on |
|---|---|
| `10-discovery/VALIDATION-PLAN.md:13` | accepting the H1–H12 pass marks (see §1 above) |
| `10-discovery/VALIDATION-PLAN.md:44` | interview start date |
| `10-discovery/VALIDATION-PLAN.md:74` | hosting choice for the pricing/waitlist page |
| `10-discovery/FEASIBILITY-SPIKES.md:625` | a Pi 4, or dropping aarch64 from D-015 — **answer with D-078** |
| `10-discovery/CHARTER-USERS.md:99` | names of places to recruit |
| `10-discovery/DEMO-BUILD.md:54` | one home location for `globe_session` |
| `10-discovery/OPPORTUNITY-ASSESSMENT.md:181` | an owner input in the positioning section |
| `00-foundation/BUILD-PLAN.md:73` | the code repo's name, and whether code exists |
| `SECURITY.md:9` | setting up the security contact address |
| `80-go-to-market/trust/SECURITY-OVERVIEW.md:106` | budget and timing for an independent review |
| `90-operations/OPS-AGENT.md:72` | the per-run spend cap |

Three markers are **not** owner inputs and should not be counted against Ek:
`AGENTS.md:60`, `10-discovery/README.md:47` and `90-operations/OPS-AGENT.md:44`
describe the convention itself, `README.md:17` points at this digest, and
`prompts/ops/T4-blocked-digest.md` contains the phrase twice because it is the
prompt that generates this page. The honest count of **questions** waiting on Ek
is therefore closer to **17**, not 31.

## Not blocked, and worth saying

No increment is active, so no build work is waiting. All twelve spikes have run
and **seven now pass**; what remains unanswered needs hardware or a decision, not
another spike. S7's Chromium arm was the last open spike question and it closed
on 2026-10-05 — the `CACertificates` enterprise policy makes Chromium trust the
CA, with a control confirming the policy is what does it.
