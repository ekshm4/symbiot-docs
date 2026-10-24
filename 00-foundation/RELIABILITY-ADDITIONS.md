# Selected reliability and recovery additions

**Status: Selected for implementation · 2026-10-19 (D-079).** This is an additive work track derived from a Wazuh capability comparison. Symbiot's accepted product decisions and implementation remain authoritative. The existing 756/945 completion milestone is tracked separately; these additions do not change its denominator or rewrite its requirements.

The implementation sequence and current code evidence are tracked in symbiot-gpt/docs/RELIABILITY-ADDITIONS.md. The proposals are decomposed into numbered requirements and named tests before each slice is pulled into the new increment.

| ID | Selected addition | Owning plan areas | Phase |
|---|---|---|---|
| P01 | Pipeline stage counters and loss visibility | health, event queue, normalization, event stream | A — initial implementation |
| P02 | Inventory generations and freshness | System Map, system inventory, App cache | B — initial process-tree implementation |
| P03 | Bounded durable scan jobs | Config Check, Vuln Check, module health | B — local bounded process and Debian/Ubuntu package inventory jobs implemented; full Config evaluator and broader vulnerability coverage pending |
| P04 | Validated offline content generations | Threat Intel, Vuln Check, enrichment, rules | B — IOC and vulnerability generations coexist; owner-configured Ed25519 signatures or explicit unverified imports are validated before activation; bounded read-only apt preview and durable human-started apt review implemented; broader ecosystem coverage pending |
| P05 | Deterministic decoder-to-alert replay | Log Stream, rules, rules UI | B — shared live/replay correlation evaluation, bounded side-effect-free replay, and partial-coverage reporting implemented; a normalized process/network/DNS/file socket matrix matches live detection without side effects, and a 61-pair normalized category/type live/replay socket matrix passes; 15 positive/negative normalized source-field operator pairs now match live detection; raw DNS-wire, /proc process, /proc TCP, eBPF process-record and eBPF TCP-record replay fixtures pass; file-source and live kernel attachment evidence remain pending; encrypted typed named lists now feed live detection and replay, with eight prior revisions available for selected replay; missing list references exclude the entire rule and are reported |
| P06 | Effective configuration origins and safe previews | config system, settings, audit | A — generation-bound read-only preview and origins are implemented; clamp/truncation/TOML bounds and loopback-alias consistency now have unit and socket checks; broader actor/failure matrix remains pending |
| P07 | Connection identity health and owner-led recovery | pairing, paired devices, connection health | A diagnostics, C recovery — isolated live OpenSSH/direct-Agent acceptance passed with both the debug Agent and the package-extracted eBPF-enabled Agent; owner recovery remains guidance-only |
| P08 | Local desktop alert notices and digest | alert cards, status bar, App settings | C — opt-in local notices and retained-alert digest implemented; numeric Agent severity 4–5 now drives urgent delivery and the digest; live OS notification delivery e2e remains pending |
| P09 | Bounded, redacted evidence export | details, retention, evidence transfer | C — Settings export supports selected retained events, alerts, and audit with record and byte caps, redaction including compressed/mapped/scoped IPv6, a bounded prefix fit, and an omission manifest; a selected oversized record cannot silently produce a successful evidence-free export, while a genuinely empty source can export its manifest; local tests pass |
| P10 | Encrypted backup and restore rehearsal | encrypted storage, CLI, packaging | C — extracted eBPF-enabled GPT package CLI passed interactive backup/restore; installed-service rehearsal pending |
| P11 | Bounded admission and typed error details | Tool API, socket server, Agent client | A — typed outcome/retry metadata, 20-client admission, overload recovery, and pinned desktop disconnect handling implemented; mid-flight per-tool and package-extracted Agent refusal/recovery cases pass; normal desktop-to-package SSH relay and PTY pass; mid-flight failure evidence pending |
| P12 | Permission and failure evidence matrix | tools, actor policy, integration tests | A — registry-wide malformed requests, nine current direct-write actor denials, pre-handshake refusals for twenty-three current reliability tools, overloaded-socket write refusals, and desktop disconnect cases covered; mid-flight per-tool and desktop-to-package evidence pending; package-extracted Agent refusal/recovery cases pass |
| P13 | Action outcome reconciliation | action executor, Plan View, audit | B — encrypted intent/result journal now covers auto-gated plan execution, confirmation, and explicit retry; post-effect journal failure and real socket-server crash/restart tests pass with a production geo-setting effect persisted across the crash; packaged daemon rehearsal remains |
| P14 | File baseline reconciliation after gaps | File Watch, event pipeline | B |
| P15 | Assessment freshness and incomplete evidence | Config Check, Vuln Check, compliance | B — source age, clock skew, incomplete process/package inventory, and non-passing feed status, apt preview, and saved apt review with interrupted/stale/missing-source handling implemented; Config Check has a bounded parser and 50-check built-in preview and an encrypted 30-run partial-review history wired through Agent API and Modules; the remaining SSH Match-context, firewall, other update mechanisms and active security-repository and successful-upgrade verification, full sudo policy interpretation (the partial scanner now detects NOPASSWD tags and Defaults !authenticate), other users' and sudo PATH entries, and other mount contexts, schedule, full scored results, and broader vulnerability coverage remain pending |
| P16 | Docker event-gap recovery | Container Watch, container view | B |

The 50th partial Config Check check reads bounded effective APT configuration and recognizes Debian or Ubuntu unattended-upgrades security origins. Missing or ambiguous origins stay unknown; it does not verify an active repository or successful upgrade, and the preview remains non-passing.

## Agent-only source branch

The `gpt/standalone-agent` orphan branch contains a copy of the Agent source, eBPF crates, package scripts, Agent fixtures, and its install/SSH guide. The desktop code stays on `gpt/frontend-replacement`, where the Agent also remains. A fresh eBPF-enabled package built from the isolated branch passed package structure, maintainer-script lifecycle, refusal/admission/lost-reply fixtures, and direct OpenSSH relay plus PTY acceptance against the GPT desktop. This verifies the copied package path, not an installed-service upgrade on another PC. Keep the branch in sync when Agent code changes.

## Constraints

The current GPT implementation setup guide for a separate Agent PC and direct SSH connection is [Install and connect the GPT Agent](gpt-remote-agent-guide.md).

- Keep the current standalone symbiotd model and direct desktop-to-Agent OpenSSH relay. Do not add a manager tier, hosted CA, public listener, password storage, or automatic SSH trust changes.
- Preserve local-first defaults and human confirmation for destructive effects. Unknown action outcomes are never retried automatically.
- P07 diagnostics respect OpenSSH's existing host-key verification. P10 uses a portable, separately entered recovery passphrase that is never persisted. Restoring a clone must not silently duplicate a live Agent identity.
- Keep the additions in their own increment and evidence track. Do not renumber, remove, or rewrite existing behaviors.

## Delivery phases

1. **Evidence and safeguards:** P01, P06, P11, P12, and read-only P07 diagnostics.
2. **Reliable processing:** P02–P05 and P13–P16.
3. **Local delivery and recovery:** P08–P10 and owner-led P07 recovery.

Each phase follows the existing frontend → backend → Agent → integration order. Candidate limits from the comparison are not treated as measured budgets; acceptance tests establish safe values before release.

## Status

Selection is not completion. Each item remains Planned in product documentation and is reported as implemented only after its named tests and required integration evidence pass.

| Phase | Items | State |
|---|---|---|
| A | P01, P06, P07 diagnostics, P11, P12 | In progress; P01 socket loss evidence, P11 typed overload recovery, and P12 actor/malformed/pre-handshake/load/disconnect coverage pass; package-extracted Agent refusal/recovery cases pass; desktop-to-package mid-flight evidence pending |
| B | P02–P05, P13–P16 | In progress; process/package inventory, bounded jobs, offline imports, replay correlation, action journal, file/Docker gap recovery, and incomplete assessment status have targeted tests; Config Check and broader vulnerability coverage and acceptance pending |
| C | P07 recovery, P08–P10 | In progress; opt-in local notices, redacted App export, encrypted Agent backup/restore and identity checks have targeted tests; packaged/live-OS acceptance pending |

## P05 named lookup generation

The Agent stores bounded typed named lists in its encrypted module store. The desktop Rules page lets a human add values or explicitly replace a list. `lookups.list` exposes names, kinds, counts, revision, and digest; `lookups.update` validates IP, CIDR, domain, hash, and text values and records a metadata-only audit entry. Live detection and retained-event replay use the same active generation. Rules referencing an absent list are skipped, including negated and suppression expressions. Replay reports list coverage and the generation digest, which contributes to its run ID. Agent library, socket, alert, and desktop Rules UI checks pass. The encrypted catalog retains eight prior revisions in addition to the current one. The Rules page can select a retained revision for replay; an expired revision is rejected. Replay defaults to the latest revision and does not automatically select the list state from each event’s capture time.

## P05 raw process and network decoder evidence

Fixture bytes from `/proc` process and TCP tables, plus feature-gated eBPF process and TCP record structs, now run through their production userspace decoders, normalization, live alert detection, encrypted event storage, and read-only socket replay. The fixtures compare rule IDs, repeat replay for deterministic results, and verify unchanged event/audit counts. The eBPF record fixtures do not attach probes to the kernel. File-source raw replay and privileged live attachment remain pending.

## P12 named lookup failure matrix

The newly added `lookups.update` human write and `lookups.list` read are included in the socket and desktop transport matrices. Denied, malformed, overloaded, pre-handshake, and unterminated requests leave the encrypted lookup revision unchanged. A completed update with a lost reply is readable from a fresh socket and a reopened encrypted store with its audit record. An extracted eBPF-enabled debug GPT package passes actor and malformed-input refusal plus truncated-reply recovery for this tool. The serial 70-case Agent socket suite passes; three inventory fixtures timed out in a parallel run and passed serially.
