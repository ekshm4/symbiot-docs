# Symbiot — Documentation, Plans and Prompts

**See everything. Share nothing.** A local-first security and observability
cockpit for Linux: a light Agent (`symbiotd`) on every machine, and a
desktop App that shows what every program is doing, explains anything
unusual in one plain sentence, and lets you act safely.

## Where things stand (2026-10-03)

| | |
|---|---|
| **Stage** | Discovery (`10-discovery/`). Of its three tracks only feasibility has moved, and it is now **answerable**: **all 12 spikes run** — S1, S3, S4, S7, S10, S11, S12 pass; S2, S5, S6, S8, S9 partial with written fixes. Nothing is unrun; what is still unanswered needs hardware or a decision, not another spike (`FEASIBILITY-SPIKES.md` §3). Every spike the gate names has been run, though F2 is not met (D-078). Charter-user interviews and the L0 prototype have **not started**, and neither has the viability track. |
| **Next gate** | Validation gate (`10-discovery/VALIDATION-PLAN.md` §4, D-061). **All 12 spikes have run, but the gate's F2 clause is not met: S2 is partial (no Pi) while §1 requires it to pass — see D-078.** The value, usability and viability evidence is all still missing: no charter users recruited, no prototype round run, no buyer interview. The §1 pass marks are still **NEEDS EK**, and the rule forbids moving one after seeing a result, so they must be fixed before any interview. **Two things are on the critical path, and neither is another spike: that evidence, and D-078.** |
| **Active increment** | none yet. Increment 0 starts after the gate (`20-increments/`) |
| **v1** | increments 0 → 1 → 2: 69 specs, 423 of 962 behaviors. The rest waits in a ranked return queue. Nothing is deleted. |
| **Build order** | inside every increment: frontend → backend → agent → integration (D-063) |
| **Waiting on Ek** | `DECISIONS-NEEDED.md` and the `NEEDS EK` markers (Ops Agent T4 lists them) |

## Read in this order

Agents (Claude Code and others) start with **`AGENTS.md`**; `CLAUDE.md` points to it.

1. **`MASTER-PLAN.md`**: why the project is shaped this way, and what
   comes next.
2. **`10-discovery/README.md`**: how we find out whether it's worth
   building, and for whom.
3. **`15-design/README.md`**: the design versions, and how a new one
   flows into the specs.
4. **`20-increments/README.md`**: what gets built, in which order, and the
   return queue.
5. **`00-foundation/BUILD-PLAN.md`**: the rules for building. Then
   `vision.md`, `principles.md`, `decisions-log.md`.
6. **`prompts/README.md`**: every prompt an agent runs, and when to use it.
7. The spec library (`01-frontend`, `02-backend`, `03-agent`,
   `99-integration`): only the specs the active increment pulls.

## Layout

| Folder | What | Specs | Behaviors |
|--------|------|------:|----------:|
| `00-foundation/` | vision, principles, decisions, build plan, **contracts**, design tokens, mocks, diagrams | — | — |
| `10-discovery/` | opportunity, personas, charter users, interview and test scripts, demo build, spikes, validation gate | — | — |
| `15-design/` | Claude Design versions (v1, v2), screen → spec map, design log, and the adoption loop | — | — |
| `20-increments/` | increments 0–2 (v1) and the ranked return queue; every behavior placed exactly once | — | — |
| `prompts/` | design, build, discovery, planning and ops prompts, each with inputs, outputs and gate | — | — |
| `01-frontend/` | spec library: the App's screens (React); full design brief in `DESIGN-BRIEF.md` | 60 | 349 |
| `02-backend/` | spec library: the App's Rust side | 18 | 101 |
| `03-agent/` | spec library: `symbiotd` + CLI, a Wazuh-style agent and manager in one daemon | 71 | 463 |
| `99-integration/` | spec library: wiring, end-to-end tests, packaging, release | 6 | 49 |
| `80-go-to-market/` | trust documents now; positioning, scope, pricing and launch after the gate | — | — |
| `90-operations/` | the Ops Agent (project automation with approval gates) | — | — |
| `artifacts/` | sources of the claude.ai pages: Test Tracker, Architecture Diagrams (+ rendered images) | — | — |
| `tools/docs/` | `check_docs.py` (CI runs it), `gen_docs.py` (generated files), `toolcov.py` | — | — |
| | | **155** | **962** |

Every spec is a `product.md` (what and why, numbered behaviors, plain
language) and a `tech.md` (plan, one named test per behavior), following
`00-foundation/spec-template.md`. The Agent exposes 170 tools; each is
called by a screen or marked palette-only (`COVERAGE.md` §5).
`COVERAGE.md` §6 shows where every spec is built.

## History

- `00-foundation/CHANGES-rebuild.md`: the rebuild (frontend → backend →
  agent docs, 30 new specs)
- `00-foundation/CHANGES-wave1.md`: discovery, trust and the Ops Agent
- `00-foundation/CHANGES-passA.md`: increments, the return queue and the
  prompts folder
- `00-foundation/CHANGES-passB.md`: the global assistant, model-adaptive AI
  and the design handoff

Generated files (`README.md`, `COVERAGE.md`, `DECISIONS-NEEDED.md`, group
READMEs) come from `tools/docs/gen_docs.py`. Edit the generator, not the
output.

## File tree

```
symbiot-docs/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── MASTER-PLAN.md
├── SECURITY.md
├── COVERAGE.md
├── DECISIONS-NEEDED.md
├── 00-foundation/
│   ├── AGENT-VS-WAZUH.md
│   ├── BUILD-PLAN.md
│   ├── CHANGES-batch2.md
│   ├── CHANGES-batch3.md
│   ├── CHANGES-passA.md
│   ├── CHANGES-passB.md
│   ├── CHANGES-rebuild.md
│   ├── CHANGES-wave1.md
│   ├── README.md
│   ├── RELIABILITY-ADDITIONS.md
│   ├── agent-handoff-guide.md
│   ├── architecture.md
│   ├── decisions-log.md
│   ├── definition-of-ready.md
│   ├── glossary.md
│   ├── gpt-remote-agent-guide.md
│   ├── plain-language-guide.md
│   ├── principles.md
│   ├── reference-map.md
│   ├── spec-template.md
│   ├── tech-stack.md
│   ├── vision.md
│   ├── archive/
│   │   ├── 02-connection-manager-SECTION-before-split.md
│   │   ├── 05-ai-layer-SECTION-before-split.md
│   │   ├── 06-coding-agent-SECTION-before-split.md
│   │   ├── agent-README-original.md
│   │   ├── app-README-original.md
│   │   └── top-README-original.md
│   ├── contracts/
│   │   ├── action-schema.md
│   │   ├── agent-internal-interfaces.md
│   │   ├── alert-schema.md
│   │   ├── app-agent-protocol.md
│   │   ├── app-feature-interface.md
│   │   ├── auth-and-pairing.md
│   │   ├── config-schema.md
│   │   ├── event-schema.md
│   │   ├── llm-provider-interface.md
│   │   ├── ml-dataset-and-model.md
│   │   ├── module-interface.md
│   │   ├── operator-permissions.md
│   │   ├── proxy-policy-format.md
│   │   ├── rule-format.md
│   │   ├── storage-api.md
│   │   ├── terminal-protocol.md
│   │   ├── tool-api.md
│   │   ├── tool-schema.md
│   │   └── workspace-schema.md
│   ├── design/
│   │   ├── component-library.md
│   │   ├── design-tokens.md
│   │   └── motion-and-states.md
│   ├── diagrams/
│   │   ├── 01-agent-data-path.mmd
│   │   ├── 02-agent-control-path.mmd
│   │   ├── 03-agent-lifecycle.mmd
│   │   ├── 04-app-backend.mmd
│   │   ├── 05-operator-flow.mmd
│   │   └── README.md
│   └── mocks/
│       ├── fixtures.md
│       ├── mock-agent.md
│       ├── mock-app-client.md
│       ├── mock-llm.md
│       └── mock-module-host.md
├── 10-discovery/
│   ├── CHARTER-USERS.md
│   ├── DEMO-BUILD.md
│   ├── FEASIBILITY-SPIKES.md
│   ├── INTERVIEW-AND-TEST-GUIDE.md
│   ├── OPPORTUNITY-ASSESSMENT.md
│   ├── PERSONAS.md
│   ├── README.md
│   ├── VALIDATION-PLAN.md
│   ├── results/
│   │   ├── README.md
│   │   ├── rounds/
│   │   └── spikes/
│   │       ├── S1-ebpf-load.md
│   │       ├── S10-install.md
│   │       ├── S11-route-probing.md
│   │       ├── S12-self-tamper.md
│   │       ├── S2-capture-budget.md
│   │       ├── S3-attribution.md
│   │       ├── S4-blocking.md
│   │       ├── S5-app-render.md
│   │       ├── S6-sqlcipher.md
│   │       ├── S7-tls-inspection.md
│   │       ├── S8-local-llm.md
│   │       ├── S9-isolation-forest.md
│   │       └── logs/
│   │           ├── S1/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── debian12-dmesg.txt
│   │           │   ├── debian12-facts.txt
│   │           │   ├── debian12.txt
│   │           │   ├── fedora44-dmesg.txt
│   │           │   ├── fedora44-facts.txt
│   │           │   ├── fedora44.txt
│   │           │   ├── guest-s1-verify-debian-12.log
│   │           │   ├── guest-s1-verify-ubuntu-2204.log
│   │           │   ├── host-caps-only.txt
│   │           │   ├── host-keepset.txt
│   │           │   ├── host-kernel7.txt
│   │           │   ├── ubuntu2204-dmesg.txt
│   │           │   ├── ubuntu2204-facts.txt
│   │           │   └── ubuntu2204.txt
│   │           ├── S10/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── debian12-hardening-install-timing.txt
│   │           │   ├── debian12-hardening-leftovers.txt
│   │           │   ├── debian12-hardening-post-install.txt
│   │           │   ├── debian12-hardening-uninstall.txt
│   │           │   ├── debian12-install-timing.txt
│   │           │   ├── debian12-leftovers.txt
│   │           │   ├── debian12-post-install.txt
│   │           │   ├── debian12-recheck-install-timing.txt
│   │           │   ├── debian12-recheck-leftovers.txt
│   │           │   ├── debian12-recheck-post-install.txt
│   │           │   ├── debian12-recheck-uninstall.txt
│   │           │   ├── debian12-uninstall.txt
│   │           │   ├── fedora44-install-timing.txt
│   │           │   ├── fedora44-leftovers.txt
│   │           │   ├── fedora44-post-install.txt
│   │           │   ├── fedora44-uninstall.txt
│   │           │   ├── guest-s10-verify-debian-12.log
│   │           │   ├── matrix-s10-verify.jsonl
│   │           │   ├── preflight-tests.txt
│   │           │   ├── ubuntu2204-install-timing.txt
│   │           │   ├── ubuntu2204-leftovers.txt
│   │           │   ├── ubuntu2204-post-install.txt
│   │           │   └── ubuntu2204-uninstall.txt
│   │           ├── S11/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── guest-s11-debian-12.log
│   │           │   ├── guest-s11-ubuntu-2204.log
│   │           │   └── matrix-s11.jsonl
│   │           ├── S12/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── guest-s12-debian-12.log
│   │           │   ├── guest-s12-ubuntu-2204.log
│   │           │   └── matrix-s12.jsonl
│   │           ├── S2/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── bpf-stats-exec.txt
│   │           │   ├── bpf-stats.txt
│   │           │   ├── matrix-drain.txt
│   │           │   ├── matrix-flood.txt
│   │           │   ├── matrix-idle-normal.txt
│   │           │   ├── matrix-nowakeup.txt
│   │           │   └── matrix-rate-curve.txt
│   │           ├── S3/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── s3-full.txt
│   │           │   ├── s3-noprime.txt
│   │           │   └── s3-prime.txt
│   │           ├── S4/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── guest-s4-debian-12.log
│   │           │   ├── guest-s4-ubuntu-2204.log
│   │           │   └── matrix-s4.jsonl
│   │           ├── S5/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── matrix-blink.jsonl
│   │           │   ├── matrix-webkit.jsonl
│   │           │   ├── mem-leak-90s.tsv
│   │           │   ├── mem-sock-1000ep.tsv
│   │           │   ├── mem-sock-150ep.tsv
│   │           │   ├── mem-sock-2000ep.tsv
│   │           │   ├── mem-sock-200eps.tsv
│   │           │   ├── mem-sock-500ep-throt3.tsv
│   │           │   ├── mem-sock-500ep-unthrot.tsv
│   │           │   ├── mem-sock-emit1ms.tsv
│   │           │   ├── mem-sock-emit50ms.tsv
│   │           │   ├── mem-sock-nobundle.tsv
│   │           │   ├── mem-sock-reduced.tsv
│   │           │   ├── mem-synthetic-idle.tsv
│   │           │   └── raw/
│   │           │       ├── blink-first-run.txt
│   │           │       ├── blink-idle-500ep.txt
│   │           │       ├── blink-nobundle-500ep.txt
│   │           │       ├── blink-reduced-500ep.txt
│   │           │       ├── blink-throttled-3s-500ep.txt
│   │           │       ├── blink-unthrottled-1000ep.txt
│   │           │       ├── blink-unthrottled-150ep.txt
│   │           │       ├── blink-unthrottled-500ep.txt
│   │           │       ├── mock-agent-stderr.txt
│   │           │       ├── webkit-leak-90s.txt
│   │           │       ├── webkit-sock-1000ep.txt
│   │           │       ├── webkit-sock-150ep.txt
│   │           │       ├── webkit-sock-2000ep.txt
│   │           │       ├── webkit-sock-200eps.txt
│   │           │       ├── webkit-sock-500ep-throt3.txt
│   │           │       ├── webkit-sock-500ep-unthrot.txt
│   │           │       ├── webkit-sock-emit1ms.txt
│   │           │       ├── webkit-sock-emit50ms.txt
│   │           │       ├── webkit-sock-nobundle.txt
│   │           │       ├── webkit-sock-reduced.txt
│   │           │       └── webkit-synthetic-idle.txt
│   │           ├── S6/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── all-summaries.jsonl
│   │           │   ├── behaviour-checks.txt
│   │           │   ├── crash-kill9.txt
│   │           │   ├── environment.txt
│   │           │   ├── matrix-amplification.txt
│   │           │   ├── matrix-cardinality-hdd.jsonl
│   │           │   ├── matrix-cardinality-tmpfs.jsonl
│   │           │   ├── matrix-checkpoint.txt
│   │           │   ├── matrix-cipher-cost.txt
│   │           │   ├── matrix-ckpt-thread.txt
│   │           │   ├── matrix-controls.txt
│   │           │   ├── matrix-generator-cost.txt
│   │           │   ├── matrix-retention.jsonl
│   │           │   ├── matrix-throughput.txt
│   │           │   ├── matrix-tmpfs-bracket.txt
│   │           │   ├── trace-200.tsv
│   │           │   └── wal-growth.txt
│   │           ├── S7/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── guest-s7-debian-12.log
│   │           │   └── matrix-s7.jsonl
│   │           ├── S8/
│   │           │   ├── PROVENANCE.txt
│   │           │   ├── environment.txt
│   │           │   ├── matrix-s8.txt
│   │           │   ├── run.txt
│   │           │   └── s8-results.json
│   │           └── S9/
│   │               ├── PROVENANCE.txt
│   │               ├── environment.txt
│   │               ├── matrix-s9-extraction.txt
│   │               ├── matrix-s9.jsonl
│   │               ├── run-default.txt
│   │               └── run-with-extraction.txt
│   └── templates/
│       ├── charter-agreement.md
│       └── session-notes.md
├── 15-design/
│   ├── DESIGN-LOG.md
│   ├── README.md
│   ├── SCREEN-MAP.md
│   └── versions/
│       ├── symbiot-desktop-v1.html
│       └── symbiot-desktop-v2.html
├── 20-increments/
│   ├── README.md
│   ├── RETURN-QUEUE.md
│   ├── inc-0-walking-skeleton/
│   │   └── INCREMENT.md
│   ├── inc-1-see/
│   │   └── INCREMENT.md
│   ├── inc-2-stop-and-server/
│   │   └── INCREMENT.md
│   └── inc-3-reliability-recovery/
│       └── INCREMENT.md
├── prompts/
│   ├── README.md
│   ├── design/
│   │   ├── claude-design-L0.md
│   │   ├── claude-design-assistant.md
│   │   ├── claude-design-full.md
│   │   ├── claude-design-palette.md
│   │   ├── claude-design-refine.md
│   │   ├── claude-design-v2-fixes.md
│   │   └── design-to-specs.md
│   ├── build/
│   │   ├── build-kickoff-increment.md
│   │   └── spike-runner.md
│   ├── discovery/
│   │   ├── interview-synthesis.md
│   │   └── prototype-round-review.md
│   ├── ops/
│   │   ├── T1-build-runner.md
│   │   ├── T10-worry-list.md
│   │   ├── T2-docs-consistency.md
│   │   ├── T3-dor-lint.md
│   │   ├── T4-blocked-digest.md
│   │   ├── T5-feedback-triage.md
│   │   ├── T6-metrics-rollup.md
│   │   ├── T7-drafts.md
│   │   ├── T8-competitor-watch.md
│   │   └── T9-release-notes.md
│   └── planning/
│       ├── pull-next-increment.md
│       └── spec-refresh.md
├── 01-frontend/
│   ├── DESIGN-BRIEF.md
│   ├── README.md
│   ├── 01-ui-shell/  (7 specs)
│   ├── 02-connections-ui/  (3 specs)
│   ├── 03-user-layer/  (6 specs)
│   ├── 04-action-confirm-ui/  (3 specs)
│   ├── 05-ai-ui/  (3 specs)
│   ├── 06-terminal-and-coding-ui/  (4 specs)
│   ├── 07-canvas-builder/  (5 specs)
│   ├── 08-feature-views/  (10 specs)
│   ├── 09-visual-views/  (5 specs)
│   ├── 10-module-detail-views/  (10 specs)
│   └── 11-settings/  (4 specs)
├── 02-backend/
│   ├── README.md
│   ├── 01-agent-connections/  (2 specs)
│   ├── 02-ai-engine/  (10 specs)
│   ├── 03-coding-runtime/  (4 specs)
│   └── 04-local-app-data/  (2 specs)
├── 03-agent/
│   ├── AGENT-LIFECYCLE.md
│   ├── README.md
│   ├── 01-runtime/  (6 specs)
│   ├── 02-capture-core/  (8 specs)
│   ├── 03-event-pipeline/  (8 specs)
│   ├── 04-action-executor/  (5 specs)
│   ├── 05-detection-modules/  (5 specs)
│   ├── 06-assessment-modules/  (6 specs)
│   ├── 07-collection-modules/  (5 specs)
│   ├── 08-response-modules/  (4 specs)
│   ├── 09-traffic-and-privacy/  (5 specs)
│   ├── 10-media-pipeline/  (4 specs)
│   ├── 11-ml-engine/  (5 specs)
│   ├── 12-tool-api/  (6 specs)
│   └── 13-cli-and-packaging/  (4 specs)
├── 99-integration/
│   ├── SECTION.md
│   ├── agent-app-wiring/  (UPDATED)
│   ├── end-to-end-tests/  (UPDATED)
│   ├── multi-agent-tests/
│   ├── packaging/
│   ├── release-checklist/
│   └── reliability-additions/
├── 80-go-to-market/
│   ├── README.md
│   └── trust/
│       ├── SECURITY-OVERVIEW.md
│       └── WHAT-LEAVES-YOUR-MACHINE.md
├── 90-operations/
│   ├── OPS-AGENT.md
│   ├── README.md
│   ├── reports/
│   │   └── 2026-W41-blocked.md
│   └── runs/
│       └── 2026-10-05-T4.md
├── artifacts/
│   ├── README.md
│   ├── architecture-diagrams/
│   │   ├── index.html
│   │   └── images/
│   │       ├── 01-agent-data-path.png
│   │       ├── 01-agent-data-path.svg
│   │       ├── 02-agent-control-path.png
│   │       ├── 02-agent-control-path.svg
│   │       ├── 03-agent-lifecycle.png
│   │       ├── 03-agent-lifecycle.svg
│   │       ├── 04-app-backend.png
│   │       ├── 04-app-backend.svg
│   │       ├── 05-operator-flow.png
│   │       └── 05-operator-flow.svg
│   └── test-tracker/
│       └── index.html
├── tools/
│   └── docs/
│       ├── README.md
│       ├── check_docs.py
│       ├── gen_docs.py
│       ├── maps.json
│       ├── planned-paths.txt
│       ├── toolcov.json
│       ├── toolcov.py
│       └── archive/
│           ├── gen_increments.py
│           └── increment_data.py
└── .github/
    └── workflows/
        └── docs-check.yml
```

Every section folder also holds its `SECTION.md`; every spec folder holds
`product.md` and `tech.md`. Spec-library sections are shown with their spec count; see `COVERAGE.md` for every spec.
`90-operations/reports/`, `feedback/` and `runs/` are created by the Ops Agent's first runs.

## Sources
- The standalone prototype (`Symbiot_App__standalone.html`) — every feature it shows is specced.
- Wazuh (`wazuh/wazuh` @ `6513e55`), Warp and Wireshark — clean-room references
  only, used by the planning agent via `00-foundation/reference-map.md`; no
  code or content copied. Build agents do not read that file.
