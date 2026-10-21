# Decisions Log

Every design decision, with its status. Build agents treat **Accepted**
decisions as fixed. **Proposed** decisions are the planning agent's
recommended defaults — they stay Proposed until the owner (Ek) approves or
changes them, and no section that depends on a Proposed decision may be
handed off until it is Accepted.

Status values: `Accepted` · `Proposed` · `Superseded by D-xxx` · `Rejected`

---

## Accepted

### D-002 — Do not fork Warp; borrow patterns only
- **Status:** Accepted · 2026-09-19
- **Decision:** Symbiot is not built on a Warp fork. We adopt Warp's design
  language (dark, monospace, command blocks, command palette) and patterns
  (execution profiles, Entity-Handle state, spec-driven workflow) only.
- **Why:** Warp is ~438 MB / 80+ crates, mostly terminal code we don't need;
  AGPLv3 would force Symbiot under AGPL; upstream merges would be a
  permanent maintenance cost.
- **Consequences:** no Warp code in the repo.

### D-003 — Tauri v2 + React for the App
- **Status:** Accepted · 2026-09-19
- **Decision:** App uses Tauri v2 with React + TypeScript + Vite, reusing the
  prototype's React/React Flow direction.
- **Why:** 5–15 MB app vs. 150 MB+ Electron; Rust backend pairs with the
  Rust Agent; full UI control including a custom title bar.
- **Options considered:** Electron (too heavy), GPUI/iced/egui (lighter but
  canvas and globe would be rebuilt from scratch), warpui (thin docs).

### D-004 — Split into Symbiot Agent and Symbiot App
- **Status:** Accepted · 2026-09-19
- **Decision:** A headless Rust daemon (`symbiotd`) does all capture,
  analysis, detection, response and storage. The App is a client.
- **Why:** lightness (App can close), privilege separation, headless
  servers, multi-machine support, independent builds.

### D-005 — Multiple Agents, no central manager
- **Status:** Accepted · 2026-09-19
- **Decision:** One App can connect to many Agents (laptop, Pi, VPS). Each
  Agent does its own analysis. There is no manager/server tier.
- **Why:** keeps the prototype's project switcher ("this machine",
  "raspberry pi", "4 VPS") without building fleet management.
- **Consequences:** amends the old "no fleet" non-goal: *fleet management,
  clustering, RBAC and a central manager* remain out of scope; *several
  directly-connected Agents* are in scope.

### D-006 — Local-first
- **Status:** Accepted · 2026-09-19
- **Decision:** No data leaves a machine by default. Anything networked is
  opt-in and visibly labeled (principle P1).

### D-007 — Wazuh is a clean-room reference; features are Symbiot's
- **Status:** Accepted · 2026-09-19
- **Decision:** Symbiot covers the full host-agent capability set of Wazuh
  (reference: `wazuh/wazuh` @ `6513e55`, v5.1.0-alpha0), described in our own
  words with our own module names. No Wazuh code, rules, decoders or SCA
  policy files are copied. Only the planning agent reads `reference-map.md`.
- **Why:** Wazuh core is GPLv2 and its engine is AGPLv3; copying would
  impose those licenses. Build agents need clear self-contained specs anyway.

### D-008 — Spec-driven, independent sections, batch order
- **Status:** Accepted · 2026-09-19
- **Decision:** Every change has `product.md` + `tech.md`. Sections depend
  only on `00-foundation` contracts. Docs are produced in batches:
  1 `00-foundation` → 2 `agent/` → 3 `app/` → 4 `99-integration`.
- **Amended by D-063 (Accepted 2026-10-02):** D-063 replaces the batch build order with
  increments (frontend → backend → agent inside each). The doc rules above
  stay.

### D-009 — Module names
- **Status:** Accepted · 2026-09-19

| Module | Section |
|--------|---------|
| File Watch, Threat Scan, Kernel Watch, DNS Watch, Threat Intel | 03-agent/05 |
| Config Check, Vuln Check, Secret Scan, Dependency Scan, System Map | 03-agent/06 |
| Log Stream, Container Watch, Cron Watch, Health Probes | 03-agent/07 |
| Response, Quarantine, USB Guard, Kill Switch | 03-agent/08 |
| Rules Engine | 03-agent/03 |

### D-010 — Agentic by design; three AI roles
- **Status:** Accepted · 2026-09-19
- **Decision:** Every capability is a tool. AI roles: **Copilot**
  (suggests only), **Operator** (acts via tools under permissions),
  **Coding Agent** (code + terminal in a workspace).

### D-011 — One control path
- **Status:** Accepted · 2026-09-19
- **Decision:** Human, CLI, Copilot, Operator, Coding Agent and remote
  clients all go through the same Tool API. Every UI action has a tool.

### D-012 — Any LLM, several at once
- **Status:** Accepted · 2026-09-19
- **Decision:** Any local or cloud model via adapters. Multiple models can
  be used simultaneously: per role, in parallel (compare), as fallback, and
  as plan reviewer.
- **Consequences:** `llm-provider-interface.md`, App sections
  `llm-providers`, `model-router`, `multi-model`, `privacy-guard`.

### D-013 — AI is optional
- **Status:** Accepted · 2026-09-19
- **Decision:** First run offers "Add a model" or "Skip for now". Every
  non-AI feature works with no model configured; AI features are hidden
  or show an "add a model" empty state.

### D-014 — All prototype features are in scope
- **Status:** Accepted · 2026-09-19
- **Decision:** Everything shown in the standalone prototype is in scope:
  canvas builder, media pipeline, labeling + training, traffic inspection,
  privacy header policies, globe, services tree, river, core, terminal
  blocks, agent plan panel, project switcher.
- **Amended by D-064 (Accepted 2026-10-02):** these all stay in the product, delivered
  in phases. v1 is increments 0 and 1; the rest waits in
  `20-increments/RETURN-QUEUE.md`.

---

### D-044 — Documentation order: frontend → backend → agent
- **Status:** Accepted · 2026-09-29
- **Decision:** The spec set is organised for reading as `00-foundation` →
  `01-frontend` (the App's React screens) → `02-backend` (the App's Rust side)
  → `03-agent` (`symbiotd`, in build order) → `99-integration`. App sections
  that owned both screens and Rust code (`app/02`, `app/05`, `app/06`) are
  split into a frontend and a backend section. Old section IDs stay valid as
  aliases (see `COVERAGE.md`).
- **Why:** the owner asked for this order; splitting screens from Rust code
  gives each build agent a smaller, single-language brief.
- **Consequences:** reading order is not build order — contracts and mocks
  still come first and sections still build in parallel. (D-063, Accepted 2026-10-02,
  makes frontend → backend → agent the build order inside each increment.) Code paths each
  section owns are unchanged.

## Accepted 2026-10-02 (formerly Proposed; accepted as written by Ek)

### D-001 — Product name is "Symbiot"
- **Status:** Accepted · 2026-10-02
- **Decision:** Use **Symbiot** everywhere. "Conduit" is retired as a
  former internal name. Studio: Absolute Symbiosis Lab.

### D-015 — Supported platforms
- **Status:** Accepted · 2026-10-02
- **Decision:** Linux 5.15+ with BTF; Ubuntu 22.04+, Debian 12+, Fedora 39+,
  Arch; x86_64 and aarch64. Older kernels: Agent refuses to start with a
  clear message (no silent degraded mode in v1).

### D-016 — Kill Switch and the Operator
- **Status:** Accepted · 2026-10-02
- **Decision:** Setting, **off by default**. Off = Operator can only
  propose the Kill Switch. On = Operator may trigger it alone when an alert
  of risk `ACT NOW` with category `exfiltration` or `c2` is open; user is
  notified instantly; one click restores the network.
- **Why:** it is reversible and non-destructive, so auto-trigger can be
  worth it — but it must be the owner's choice.

### D-017 — No unattended auto-response
- **Status:** Accepted · 2026-10-02
- **Decision:** No response action executes without confirmation, except
  what the user explicitly enables (only D-016 exists in v1). Rules can
  *propose* actions; they never execute.

### D-018 — Who can execute remotely
- **Status:** Accepted · 2026-10-02
- **Decision:** Only paired App identities with role `owner` may run
  write/destructive tools remotely. Remote Operator (AI acting on a remote
  Agent) is **disabled per Agent by default** and must be enabled on that
  Agent via its CLI. Role `viewer` is read-only.

### D-019 — Coding agent sandbox
- **Status:** Accepted · 2026-10-02
- **Decision:** Commands run by the Coding Agent execute inside a
  `bubblewrap` sandbox by default: workspace read-write, rest of the home
  directory read-only minus secret paths, network allowed (setting),
  no access to `/run/symbiot`. "Run on host" is available per command with
  confirmation.

### D-020 — Coding agent execution context
- **Status:** Accepted · 2026-10-02
- **Decision:** The Coding Agent and terminal run inside the App with the
  desktop user's privileges — never through the root Agent. The Agent
  observes them like any other process.

### D-021 — Terminal lives in the App
- **Status:** Accepted · 2026-10-02
- **Decision:** PTY sessions are owned by the App's Rust side. Plain-English
  input in the terminal routes to the AI layer; everything else runs as a
  shell command.

### D-022 — AI runs in the App only (v1)
- **Status:** Accepted · 2026-10-02
- **Decision:** The Agent never calls an LLM in v1. Headless servers use the
  CLI. The Agent offers an opt-in MCP bridge so an external AI client can
  connect under the same operator permissions.

### D-023 — Remote transport
- **Status:** Accepted · 2026-10-02
- **Decision:** Direct TCP + mTLS with certificates pinned at pairing
  (default port 47443, disabled until first pairing). Tunneling the same
  protocol over SSH or WireGuard is supported as an alternative.

### D-024 — Kill Switch keeps the control channel
- **Status:** Accepted · 2026-10-02
- **Decision:** Default Kill Switch allowlist: loopback, established
  connections to paired Apps, the configured DNS resolver, inbound SSH.
  User-editable. The App shows "Kill Switch active" on every screen.

### D-025 — Simple vs Pro
- **Status:** Accepted · 2026-10-02
- **Decision:** One UI. A **Pro** toggle expands technical details by
  default and increases density. Simple is the default for new installs.

### D-026 — Coding agent in Simple mode
- **Status:** Accepted · 2026-10-02
- **Decision:** Available in both modes. In Simple mode every file write and
  every command requires confirmation, with a plain explanation of the diff.

### D-027 — Package installs
- **Status:** Accepted · 2026-10-02
- **Decision:** Installing, removing or upgrading packages (system or
  project-level) always requires confirmation, and Dependency Scan checks
  the package before the confirm dialog is shown.

### D-028 — TLS interception
- **Status:** Accepted · 2026-10-02
- **Decision:** Off by default. Enabled per app. The local CA is generated on
  the device, its private key never leaves `/var/lib/symbiot/keys/`,
  disabling the feature removes the CA from trust stores. Header policies
  that need TLS show a clear notice before enabling.

### D-029 — One detection output
- **Status:** Accepted · 2026-10-02
- **Decision:** Signature rules and ML anomaly scoring both produce the same
  `alert-schema`. The prototype's "pre-label candidate" rules and detection
  rules are one rule format with a `mode` field (`alert` or
  `label_candidate`).

### D-030 — "The LLM never runs commands" reconciled with agentic control
- **Status:** Accepted · 2026-10-02
- **Decision:** The prototype's promise stays true in spirit: no model
  output is ever executed directly. AI roles only call typed tools; any
  write or destructive tool goes through PLAN → CONFIRM → EXECUTE under
  `operator-permissions.md`. Copilot keeps its "suggests only" rule.

### D-031 — Risk labels
- **Status:** Accepted · 2026-10-02
- **Decision:** User-facing risk labels `FYI`, `WATCH`, `ACT NOW`, mapped
  from internal severities 1–5 (see `alert-schema.md`). Event training
  labels stay `normal / suspicious / anomaly / exclude` (prototype).

### D-032 — Encrypted storage
- **Status:** Accepted · 2026-10-02
- **Decision:** SQLCipher database under `/var/lib/symbiot/`, key file
  `/var/lib/symbiot/keys/storage.key` (0600 root). TPM sealing is a later
  enhancement.

### D-033 — Readable type scale
- **Status:** Accepted · 2026-10-02
- **Decision:** Keep the prototype's look but raise the smallest type sizes
  (prototype uses 7–9 px labels) to a minimum of 11 px for labels and 13 px
  for body, for non-coder readability. See `design/design-tokens.md`.

### D-034 — Content feeds are offline-capable and opt-in
- **Status:** Accepted · 2026-10-02
- **Decision:** CVE data, IOC lists and GeoIP DB can be imported from a file
  (offline). Automatic network updates are opt-in and labeled.

### D-035 — Greenfield `tech.md` mode
- **Status:** Accepted · 2026-10-02
- **Decision:** Because most sections are new code, `tech.md` has two
  modes: **greenfield** (states target files and layout; no "current
  code" references) and **change** (real `path:line @ commit` references).
  See `spec-template.md`.

### D-036 — Agent internal interfaces contract
- **Status:** Accepted · 2026-09-19 (added in Batch 2)
- **Decision:** Agent sections meet only through traits in
  `contracts/agent-internal-interfaces.md`, with fakes in
  `crates/symbiot-testkit`.
- **Why:** capture, pipeline, executor and Tool API would otherwise depend
  on each other's code, breaking section independence (D-008).

### D-037 — All alerts come from rules or ML
- **Status:** Accepted · 2026-10-02
- **Decision:** Modules emit events and `finding` events only. Alerts are
  produced by the rules engine (each module ships built-in rules for its
  findings) or by ML scoring. When the triggering event has
  `event.category = ml`, the engine sets `detector.type = ml`.
- **Why:** one place for dedup, suppression, severity and plain templates.

### D-038 — Media work runs in a per-user helper
- **Status:** Accepted · 2026-10-02
- **Decision:** Video/audio processing runs in `symbiot-mediad`, a systemd
  **user** service (PipeWire and camera frames live in the user session).
  `symbiotd` hosts the `media` module, owns privileged steps (loading
  v4l2loopback) and relays tool calls to the helper over
  `$XDG_RUNTIME_DIR/symbiot-media.sock`.

### D-039 — Firewall backend is nftables
- **Status:** Accepted · 2026-10-02
- **Decision:** Response, Quarantine, Kill Switch and the proxy redirect use
  nftables (own tables prefixed `symbiot_`). iptables-legacy-only systems are
  unsupported in v1.

### D-040 — Vulnerability data source is OSV
- **Status:** Accepted · 2026-10-02
- **Decision:** Vuln Check and Dependency Scan use OSV-format data (offline
  import, opt-in updates). v1 distro coverage: Debian, Ubuntu, Rocky/Alma
  via OSV; Arch via its security tracker export. On other distros Vuln Check
  reports "not available for this system" while inventory still works.

### D-041 — App feature interface contract
- **Status:** Accepted · 2026-09-19 (added in Batch 3)
- **Decision:** App sections ship `FeatureModule`s and meet only through the
  services in `contracts/app-feature-interface.md`, with fakes in
  `app/src/testkit/`.
- **Why:** keeps App sections independent (D-008), mirrors D-036.

### D-042 — LLM calls run in the App's Rust side
- **Status:** Accepted · 2026-10-02
- **Decision:** Provider adapters make HTTP calls from `app/src-tauri`, not
  from the webview. API keys stay in the OS keyring and Rust memory; the
  webview receives only streamed text/tool events.
- **Why:** keys never reachable from web content; one place for the privacy
  guard; no CORS issues with local model servers.

### D-043 — App test stack
- **Status:** Accepted · 2026-10-02
- **Decision:** Vitest + React Testing Library (component), Playwright
  (e2e + screenshot) against `mock-agent` and `mock-llm`, `cargo test` for
  `src-tauri`, Storybook stories for every shared component.


### D-045 — Opt-in route probing (hop paths)
- **Status:** Accepted · 2026-10-02 (the privacy review is still to be done before route probing ships)
- **Decision:** `03-agent/03-event-pipeline/hop-path-routes` may send small
  TTL-stepped probe packets once per new public destination to learn the
  country chain (e.g. RW → KE → RU). Off by default; human-only switch;
  labeled as Symbiot's own traffic; shown as "ROUTE PROBES ON" while enabled.
- **Why:** unusual routes are a useful signal and the Globe design asked for
  hop chains; P1 allows outbound activity only when opt-in and visible.
- **Consequences:** `event-schema` 1.1.0 route fields; Globe panels render a
  hop chain only from measured routes, never estimated ones.

### D-046 — Single-machine compliance mapping
- **Status:** Accepted · 2026-10-02
- **Decision:** Add a `compliance` module that maps Config Check, Vuln Check
  and Secret Scan results to NIST 800-53, PCI DSS v4, HIPAA Security Rule,
  GDPR Art. 32 and CIS Controls v8 control IDs, with Symbiot's own one-line
  summaries. Reports are labeled "this machine only · not a certification".
- **Why:** covers Wazuh's regulatory-compliance dashboards without a
  central server; clean-room (P11), no CIS benchmark text bundled.
- **Consequences:** new spec `compliance-mapping` and `compliance-view`.

### D-047 — Opt-in cloud audit sources
- **Status:** Accepted · 2026-10-02
- **Decision:** A `cloud` collection module may poll the user's own AWS,
  Azure, Google Cloud, Microsoft 365 and GitHub audit logs with read-only
  credentials. Off by default; human-only enable; credentials encrypted on
  the Agent; "CLOUD SOURCES ON" badge while enabled.
- **Why:** covers Wazuh's cloud-security modules for a single user's own
  accounts, within P1 (opt-in, labeled — the same pattern as cloud LLMs).
- **Consequences:** `event-schema` 1.1.0 adds category `cloud`; new specs
  `cloud-integrations` and `cloud-integrations-settings`. Amends the
  "cloud wodles dropped" line in `reference-map.md` from dropped to opt-in.

### D-050 — Local saved commands and notebooks instead of Warp Drive
- **Status:** Accepted · 2026-10-02
- **Decision:** Reusable commands and runnable notebooks are stored only on
  the local machine (`02-backend/04-local-app-data/saved-commands-store`),
  shared by exporting a file. No sync service.
- **Why:** gives Warp Drive's convenience without anything leaving the
  machine (P1). See D-049 for the rejected cloud-sync option.

### D-051 — Every Agent tool has a screen or is marked palette-only
- **Status:** Accepted · 2026-10-02
- **Decision:** Every tool an Agent section exposes is called by at least
  one App spec, or is listed as "palette-only" in `COVERAGE.md` with a reason.
  `definition-of-ready.md` gains a checkbox for this.
- **Why:** the rebuild audit found 90 of 155 tools with no screen; P4 says if
  a tool exists, the UI can show it.

> D-053 to D-056 are reserved for the Part B items: n8n integration
> (integrate, never embed), playbooks, and in-app feedback. They're written
> in Wave 2 together with their specs.

### D-057 — Three demo levels; demo code never ships
- **Status:** Accepted · 2026-10-02
- **Decision:** There are three demo levels, built in order:
  - **L0:** a clickable discovery prototype. It's thrown away.
  - **L1:** the real App replaying fixtures through `mock-agent`.
  - **L2:** a live Agent on a throwaway machine running a scripted scenario.

  Demo mode (`SYMBIOT_DEMO=1`) exists only in demo builds. A release build
  fails if demo code or fixtures are in it.
- **Why:** the landing page, video, interviews and live calls must show the
  same honest thing. A prototype must never quietly turn into the product
  (Cagan, ch. 21).
- **Consequences:** `10-discovery/DEMO-BUILD.md`. A spec,
  `99-integration/demo-mode`, comes in Wave 2.

### D-058 — Limits on the Ops Agent
- **Status:** Accepted · 2026-10-02
- **Decision:** The Ops Agent (`90-operations/OPS-AGENT.md`) works on the
  project, never on a user's machine.
  - It never pushes to `main`, merges, posts publicly or sends email.
  - It uses only fine-grained, single-repo, expiring tokens.
  - It has a spend cap per run.
  - Every action it proposes waits for Ek's approval (P3 applied to
    operations).
- **Why:** automation must save time without creating new ways to leak
  secrets or speak for the founder.
- **Consequences:** `90-operations/`. A spec, `99-integration/ops-automation`,
  comes in Wave 2.

### D-059 — Principles have a priority order
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - P1, P2, P3, P5, P6 and P11 are hard lines that are never traded.
  - The rest are ranked: P12 > P9 > P7 > P8 > P4 > P10.
  - Principles beat the vision's pillars; in particular P8 Light beats the
    "Complete" pillar.
- **Why:** principles that aren't ranked can't settle real conflicts
  (Cagan, ch. 13).
- **Consequences:** `principles.md` gains the "When principles conflict"
  section.

### D-060 — No specials
- **Status:** Accepted · 2026-10-02
- **Decision:** No feature is built for one customer as a condition of a
  sale. A paying team's request goes through the same discovery as any
  other: is it valuable to many teams, is it usable, can we build it? If it
  isn't general, the answer is an integration point (Tool API, MCP,
  exports), not custom code.
- **Why:** specials turn a product into a custom software shop and freeze
  the roadmap (Cagan, ch. 32 and 38). This matters most for a solo founder.
- **Consequences:** `PRICING-AND-PACKAGING.md` (Wave 2) states it in the
  team plan terms.

### D-061 — Scope is frozen only after the prototype is tested
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - `MVP-SCOPE.md` is drafted from `PERSONAS.md`, then tested through the
    L0 prototype.
  - It's frozen only when the gates in `10-discovery/VALIDATION-PLAN.md`
    pass.
  - After the freeze, schedule slips are preferred over cutting features
    from the validated minimum, and new requirements go to the next
    release's discovery.
- **Why:** a scope that hasn't been tested is a guess; one that has been
  tested is already the minimum (Cagan, ch. 20).
- **Consequences:** Wave 2 documents wait for the validation gate. Build
  agents may run feasibility spikes before the freeze, but not
  feature work.

### D-062 — v1 primary persona
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - v1 is designed for **Amani**: a developer who runs Linux daily, looks
    after 1–3 other Linux machines, and isn't a security specialist.
  - **Lena**, a team lead who buys for 3–20 engineers, is the secondary
    persona and the person who pays.
  - Non-technical owners, SOC analysts and non-Linux users are not v1
    targets.
- **Why:** a release designed for everyone pleases no one (Cagan, ch. 17).
  Linux desktop users are mostly developers.
- **Consequences:** `10-discovery/PERSONAS.md`. Simple mode stays the
  default (D-025), but design ties go to Amani.

### D-063 — Build by increments, frontend → backend → agent inside each
- **Status:** Accepted · 2026-10-02 (amends D-008; extends D-044 from reading order to build order)
- **Decision:** Building happens in **increments**, not all sections at once.
  - Increment 0 is a walking skeleton.
  - Each later increment is a thin slice that works end to end and that
    charter users can install.
  - **Inside every increment the order is: frontend → backend → agent →
    integration.**
    1. Screens are built first against `mock-agent` and fixtures.
    2. The App's Rust side replaces the mock at the contract boundary.
    3. `symbiotd` then produces the same contract for real.
    4. `99-integration` proves the whole slice on a real machine.

  Feasibility spikes for the Agent run in parallel with the frontend step,
  so risky Agent work is known before its turn. Each increment ships with
  release notes and a rollback path, followed by one week of fixes.
- **Why:** a parallel build of 28 sections leaves nothing usable until
  almost everything is done. Building the frontend first against
  contracts lets users see and test each slice early. The contracts and
  mocks already exist for this.
- **Consequences:** `00-foundation/BUILD-PLAN.md`, `20-increments/`,
  `agent-handoff-guide.md` §6.

### D-064 — Phased scope
- **Status:** Accepted · 2026-10-02 (amends D-014)
- **Decision:** Every specced feature stays part of the product. v1 is
  increments 0 and 1. Everything else waits in
  `20-increments/RETURN-QUEUE.md` until charter-user evidence pulls it.
  Nothing is deleted.
- **Why:** D-014 makes every feature equally urgent. One part-time founder
  can't build 152 specs before the first user. (Cagan, ch. 20: a minimal
  product that has been tested.)
- **Consequences:** D-014 is read as "in scope for the product, delivered
  in phases" once this is accepted.

### D-065 — Spec library and increments
- **Status:** Accepted · 2026-10-02
- **Decision:** Specs stay in `01-frontend`, `02-backend`, `03-agent` and
  `99-integration` as a library.
  - An increment pulls whole specs, or **numbered behaviors** of a spec,
    by path.
  - Every spec belongs to at least one increment or to exactly one
    return-queue group, never both.
  - A spec is build-ready only while its increment is active.
  - Specs in the queue may be rewritten from what users teach us before
    they're pulled.
- **Why:** moving the specs would break 925 named tests, the Test Tracker
  and every cross-reference. Pointing at them keeps all three.
- **Consequences:** `definition-of-ready.md` gains a check;
  `tools/docs/check_docs.py` enforces the coverage.

### D-066 — One prompts folder
- **Status:** Accepted · 2026-10-02
- **Decision:** Every prompt an agent runs lives in `prompts/`, grouped as
  design, build, discovery, planning and ops. Each prompt states what it
  serves, its inputs, its outputs and its approval gate. The Ops Agent's
  prompts move from the Ops folder (`90-operations`) to `prompts/ops/`.
- **Why:** agents act on prompts. Scattered prompts drift away from the
  plan.
- **Consequences:** `prompts/README.md` is the index; `check_docs.py`
  checks every prompt's header.

### D-067 — A global assistant, available from every screen
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - One AI assistant opens from anywhere: the title-bar Ask button, `Ctrl+J`,
    a question typed into `Ctrl+K`, and "Ask about this" / Explain on any item.
  - It opens with the current screen and selection attached as context.
  - It runs as Copilot: it answers with read tools and proposes. Anything that
    changes the machine becomes a plan the user reviews in Plan View.
  - Copilot's ask/answer part moves from the return queue into increment 1
    (`copilot` behavior 6); plan drafts arrive with increment 2 (behavior 5).
  - Operator stays in the return queue.
- **Why:** the AI is meant to make the work easier, so it has to be one
  keystroke away on every screen. v2 of the design scattered it across three
  places.
- **Consequences:** new spec `01-frontend/05-ai-ui/assistant-panel`;
  `20-increments/` updated; design prompt
  `prompts/design/claude-design-assistant.md`.

### D-068 — The agent adapts to the model
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - Every model gets a measured capability profile and a tool strategy:
    native tools, schema-constrained JSON, a text protocol, or none (the App
    gathers the facts and the model only writes the wording).
  - Small models get at most 5 tools per turn, with simplified schemas.
  - Every call is validated, repaired once, then degraded to the next
    strategy. Nothing unvalidated runs.
  - The App renders all cards, tables and plans from validated data. Model
    output is plain text only.
  - Explain has deterministic templates for the common alert types.
  - A local eval suite scores each model per role, and the router uses those
    scores.
  - Models without native tools are no longer excluded.
- **Why:** small local models (1–3B) are the private default (P1), but many
  can't call tools or format output reliably. Excluding them would make AI
  useless on exactly the machines Symbiot is for.
- **Consequences:** new spec `02-backend/02-ai-engine/model-adapter`;
  `llm-provider-interface` 1.1.0 adds §6 (additive); `llm-providers`
  behavior 4 refreshed; `mock-llm` gains a tiny-model profile; spike S8
  covers the strategies.

### D-069 — Design handoff from Claude Design
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - The design is made in one Claude Design project and file, edited in place.
  - Each version is copied to `15-design/versions/` and logged in
    `15-design/DESIGN-LOG.md`.
  - `15-design/SCREEN-MAP.md` maps every screen to its specs and increment.
  - A new version is adopted through `prompts/design/design-to-specs.md`,
    which produces one PR: map, spec differences, draft specs or queue entries
    for anything new, and proposed token changes.
  - The HTML is a reference, never product code (D-057).
- **Why:** the design will keep moving. A fixed path from a new HTML file to
  updated specs and a buildable increment avoids re-deciding everything each
  time, and stops design from quietly adding scope.
- **Consequences:** new folder `15-design/`; new prompts in
  `prompts/design/`; `check_docs.py` checks the screen map's spec paths.

### D-070 — Color roles: teal is the brand, pink is only the alarm
- **Status:** Accepted · 2026-10-02
- **Decision:**
  - Teal `#17A398` is the brand and every primary or fix action.
  - Pink `#F5256F` is used only for ACT NOW, flagged, failing and
    destructive.
  - Amber is caution and anything leaving the machine; blue `#4C8DFF` is FYI.
  - Text on filled buttons is dark in the dark theme; the light theme uses
    darker accent variants.
  - Applied in design v2 (palette D).
- **Why:** with one pink for both brand and danger, the App looked
  permanently alarmed and real alarms stood out less. Separating the roles is
  the change with the strongest support, more than any "attractive palette"
  claim.
- **Consequences:** `00-foundation/design/design-tokens.md` gets a 1.1.0
  role update once this is accepted; the proposed values are noted in that
  file meanwhile.

## Proposed

These two came out of the S1–S10 feasibility spikes
(`10-discovery/FEASIBILITY-SPIKES.md` §3). Both change an interface or a
promise, so neither is a silent spec edit.

### D-071 — `symbiot status` and `doctor` ask the daemon over the socket
- **Status:** Proposed · 2026-10-03
- **Decision:** `symbiot status` and `symbiot doctor` get their state by
  asking `symbiotd` over `/run/symbiot/symbiotd.sock` (`0660 root:symbiot`).
  Neither reads `/var/lib/symbiot`, which stays `0700 root`.
- **Why:** S10 measured the state directory at `0700 root`, so every
  non-root `symbiot status` reports the machine is **not protected** while
  it is. This would have shipped as a bug. The `symbiot` group exists
  precisely so a normal user can reach the socket. Relaxing the directory to
  `0750 root:symbiot` would also work, but it exposes captured event data to
  every group member — the wrong trade against P1 and P6.
- **Consequences:** affects
  `03-agent/13-cli-and-packaging/install-and-service` and the CLI status
  path; a status tool call must exist on the socket API before the CLI can
  report anything. Evidence:
  `10-discovery/results/spikes/S10-install.md` §4.3.

### D-072 — How far to harden the `symbiotd` systemd unit
- **Status:** Proposed · 2026-10-03
- **Decision:** Take the eight directives that cost nothing today —
  `RestrictNamespaces=yes`, `LockPersonality=yes`,
  `MemoryDenyWriteExecute=yes`, `SystemCallArchitectures=native`,
  `RestrictSUIDSGID=yes`, `ProtectHostname=yes`, `ProtectClock=yes`,
  `UMask=0077` — and **do not** take `ProtectKernelTunables`,
  `ProtectControlGroups`, `ProtectKernelLogs` or `PrivateDevices`, because
  planned modules need what they block.
- **Why:** S10 measured the specified unit at `systemd-analyze` 7.9 EXPOSED.
  The eight above lose no function for what the Agent does and move it to
  roughly 5. The four withheld ones collide with planned work: nftables and
  sysctl writes, cgroup v2 socket matching for per-program blocking (S4),
  the `log-stream` module, and device access. The rest of the exposure is
  inherent — it runs as root with `CAP_BPF`, `CAP_SYS_ADMIN`, `CAP_KILL` and
  `CAP_CHOWN` on purpose, and that is the thing to state plainly in the trust
  docs rather than hide behind a score.
- **Consequences:** `03-agent/13-cli-and-packaging/install-and-service`
  behavior 3 gains the eight directives and a line saying why the other four
  are refused. Evidence:
  `10-discovery/results/spikes/S10-install.md` §4.4.

### D-073 — The pipeline CPU budget is restated with encryption measured in it
- **Status:** Proposed · 2026-10-03
- **Decision:** Raise the `03-agent/03-event-pipeline/SECTION.md` CPU budget to a
  figure measured with the encrypted store in place, and state its components
  (capture, storage, cipher, enrichment, rules) rather than one aggregate.
  Encryption at rest for events stays.
- **Why:** S6 measured **SQLCipher alone at 1.6 core-% per 1,000 events/s**. The
  budget allows **1 core-% per 1,000 events/s for the whole pipeline** — queue,
  normalize, enrich, store, rules and MITRE tagging included. The cipher on its
  own exceeds the entire allowance, so the budget is unreachable with an
  encrypted store whatever else is optimised. The alternative — dropping
  encryption at rest — contradicts the product: `encrypted-storage` exists so
  that "if the disk is copied, it must be unreadable". In the best configuration
  S6 found, storage alone is ~2.8 core-% per 1,000 events/s. This is the same
  defect S2 found in the capture budget: a number nobody measured. A larger
  honest budget is worth more than a small unmeasured one.
- **Consequences:** `03-agent/03-event-pipeline/SECTION.md` budget line, and the
  acceptance criterion that says the section budget is met. The index set in
  `storage-api.md` §4 is the other half of the gap and is a separate contract
  change (`10-discovery/FEASIBILITY-SPIKES.md` §3.1 item 19). Evidence:
  `10-discovery/results/spikes/S6-sqlcipher.md` §2.6 and §4.1.

### D-074 — What the default event retention actually promises
- **Status:** Proposed · 2026-10-03
- **Decision:** Keep `storage.events_max_gb = 5` as the binding default, lower
  `storage.events_max_days` to the duration 5 GB actually buys, and say plainly
  in the App and the docs that events are kept for **hours, not days**, unless
  the user raises the cap.
- **Why:** S6 measured **1,261 bytes per stored event** with the indexed set the
  contract mandates. At the ~200 events/s S2 measured on a normal desktop that
  is **21.8 GB/day**, so the 5 GB cap holds **5.5 hours**; at the 5,000
  events/s the pipeline budget names it holds **13.2 minutes**. Thirty days at
  200 events/s would need **653 GB**. "30 days or 5 GB, whichever first" reads
  like two comparable limits and is ~130× from being one. Raising the size
  default instead is not an option on a laptop.
- **Consequences:** user-visible, which is why it is a decision and not a doc
  fix — the App cannot offer a 30-day history by default, so anything in
  `01-frontend` that implies one needs re-reading, along with
  `storage-api.md` §5 and the `encrypted-storage` config table. Cutting the
  index set (§3.1 item 19) would recover about 15% of the bytes, not an order of
  magnitude. Evidence: `10-discovery/results/spikes/S6-sqlcipher.md` §2.5
  and §4.4.

### D-075 — Blocking a program, not only an address
- **Status:** Proposed · 2026-10-03
- **Decision:** Add `response.block_program` alongside `response.block_ip`,
  implemented as a cgroup the Agent owns plus an `nft socket cgroupv2` rule.
  Keep `block_ip` as it is.
- **Why:** S4 measured per-program blocking working on **both** supported
  kernels including the 5.15 floor: the rule blocks only the program inside the
  cgroup (12 blocked attempts against 0 for a program outside it) and is
  **inherited by forked and exec'd children**, so it cannot be escaped by
  spawning a helper. The S4 row anticipated that users would expect "block this
  app, as Little Snitch does", and there is now no technical reason to ship only
  address blocking. A spike that removes a limitation is worth acting on.
- **Consequences:** the real risk is **not** the nftables part. The Agent has to
  move an already-running process into a cgroup it controls, which takes it out
  of whatever cgroup systemd or the desktop put it in, with unexamined
  consequences for resource limits and for whatever else manages that tree —
  that interaction needs its own spike or a design note before this is built.
  It also retroactively justifies **D-072** withholding `ProtectControlGroups`
  from the unit, which should be noted there. Touches
  `03-agent/08-response-modules/response` and the tool list in `COVERAGE.md` §5.
  Evidence: `10-discovery/results/spikes/S4-blocking.md` §2.3 and §4.1.

### D-076 — What a blocked connection looks like to the application
- **Status:** Proposed · 2026-10-03
- **Decision:** A blocked connection must fail **immediately and visibly**
  wherever the kernel will give that behaviour, not hang. The plain-language
  layer states what the user will see inside the blocked app.
- **Why:** S4 found `reject` and `drop` **indistinguishable to the
  application** for `ip daddr` matches — both appeared as a connect timeout —
  while the cgroup match with the same `reject` verdict produced an immediate
  `ECONNREFUSED`. Nothing in the specs picks between them, and the difference is
  user-visible: a hang is indistinguishable from a broken network and will be
  reported as "Symbiot broke my internet", whereas a refusal reads as a block.
  A security tool that makes applications hang silently fails P2's spirit as
  much as a destructive action without confirmation would.
- **Consequences:** `03-agent/08-response-modules/response` picks the verdict and
  documents it; the alert and plain-language copy gain a line about what the app
  will do. Worth re-measuring against a genuinely remote destination first —
  S4 only had local targets, and the manner may differ over a real path
  (`S4-blocking.md` §4.6). Evidence: `S4-blocking.md` §2.2 and §4.2.

### D-077 — Drop `routes.method = icmp`; route probing is UDP only
- **Status:** Proposed · 2026-10-03
- **Decision:** Remove the `icmp` option from `routes.method` in
  `03-agent/03-event-pipeline/hop-path-routes` for v1. Route probing sends UDP
  with `IP_RECVERR`, which needs no capability, and the config key either goes or
  becomes a single-valued placeholder.
- **Why:** S11 measured the two options as **not equivalent**. On Debian 12
  `net.ipv4.ping_group_range` is `1 0` — an empty range — so an ICMP datagram
  socket is refused with `EACCES` to **every uid including root**; `icmp` mode
  there would need `CAP_NET_RAW` and a raw socket. On Ubuntu 22.04 the range is
  `0 2147483647` and it works unprivileged. The Agent must not change that
  sysctl: it is a system-wide security setting and altering it would contradict
  the modest footprint the trust docs promise. Meanwhile the `udp` default traced
  20 of 20 destinations with **every capability dropped**, identically to root.
  So the ICMP option buys nothing that was measured and costs a capability on
  half the platforms tested.
- **Consequences:** `hop-path-routes` behaviour 3 and its config table; the
  capability keep-set in `03-agent/01-runtime/process-and-privileges` behaviour 3
  stays as it is, which is the point — see `10-discovery/FEASIBILITY-SPIKES.md`
  §3.1 item 38. If the option is kept instead, that is a keep-set change and
  needs its own decision. Evidence:
  `10-discovery/results/spikes/S11-route-probing.md` §2.1 and §4.2.

### D-078 — Does the gate's F2 clause require the Pi, or does S2's laptop result satisfy it?
- **Status:** Proposed · 2026-10-05
- **Decision needed:** `VALIDATION-PLAN.md` §1's F1–F12 pass mark says "S1, S2,
  S3 and S10 **pass**", and §4's Pass row requires "F1–F3 + F10 pass". S2 is
  graded **partial** in `10-discovery/FEASIBILITY-SPIKES.md` §3 — the laptop half
  passes, the Pi half is unrun because there is no Pi. **So the feasibility
  quarter of the gate is not met as written.** Ek picks one:
  (a) **Hold the gate** until a Raspberry Pi 4 exists and S2's Pi half runs —
      F2 then passes or fails on evidence;
  (b) **Accept the laptop-only result as satisfying F2**, recording here why
      laptop evidence is enough for the gate and that arm64 moves to a named
      pre-release risk instead;
  (c) **Narrow the clause** to the platform actually tested, i.e. the gate
      speaks for x86_64 only and arm64 is out of scope until v1.1.
- **Why this is a decision and not an edit:** §1 ends "Never move a pass mark
  after seeing the result." The results are in, so **rewording "S2 passes" into
  "S2 passes on the laptop" is exactly the move that rule forbids** — it would
  convert a missed mark into a met one after the fact. The only legitimate routes
  are to satisfy the mark, or to decide against it in the open and say so. Note
  also that S2 cannot borrow the mark's own escape hatch: the "pass **or have a
  written fix**" allowance is granted to S5 and S6 only, while S2 is required to
  pass outright.
- **What is actually at stake:** not whether the capture layer works — it does,
  comfortably (1.02% of one core against a 1.5% budget, p99 149 µs against
  20 ms, zero drops under a 50k/s flood). What is unmeasured is the **same code
  on a Cortex-A72**, and S9 is the reason that is not a formality: its scoring
  budget has a **3.34× margin** against a slowdown commonly measured at
  **4–6×**, so a Pi is the one platform where a measured pass is known to be
  able to flip. D-015 promises aarch64.
- **Consequences:** `10-discovery/VALIDATION-PLAN.md` §1 and §4 (unedited until
  this is decided); the claim in `FEASIBILITY-SPIKES.md` §3 that the spikes
  "cover F1–F3 + F10"; and the stage line in `README.md`. Under (a) the gate
  cannot be declared on feasibility and D-061's scope freeze waits on hardware.
  Under (b) or (c) the gate can proceed, and `§3.2`'s arm64 gap becomes a release
  risk that must appear in `99-integration/release-checklist` rather than a
  discovery gap. Evidence:
  `10-discovery/results/spikes/S2-capture-budget.md`,
  `10-discovery/results/spikes/S9-isolation-forest.md` §6.

### D-079 — Additive reliability and recovery work
- **Status:** Accepted · 2026-10-19
- **Decision:** Select P01–P16 from the Wazuh comparison for additive implementation in a separate reliability-and-recovery track. Preserve all existing Symbiot requirements, accepted decisions, and the separate 756/945 completion milestone.
- **Why:** The owner selected all sixteen proposals. They improve visibility, safe processing, action outcome evidence, and local recovery while fitting the current product when adapted to its interfaces.
- **Consequences:** Create Increment 3 and decompose every selected addition into owning specs with new behavior IDs and named tests. Keep the standalone Agent and direct SSH relay model; do not add a central manager. Adapt P07 to OpenSSH host-key ownership. P10 uses a portable, separately entered passphrase and explicit identity handling on restore.

## Rejected or deferred

### D-048 — Central manager, fleet management and clustering
- **Status:** Rejected · 2026-09-29 (reaffirms D-005)
- **Decision:** Symbiot will not add a Wazuh-style manager, indexer, cluster,
  RBAC or agent enrollment server. Several directly connected Agents per App
  remain the model.
- **Why:** D-005 (Accepted) and P1: no server tier, no data leaving machines.
- **Revisit if:** the owner explicitly overrides D-005.

### D-049 — Warp Drive-style cloud sync of commands and notebooks
- **Status:** Rejected · 2026-09-29
- **Decision:** No cloud sync or team library. Replaced by D-050 (local).
- **Why:** P1 — nothing leaves the machine by default.

### D-052 — Windows and macOS Agents
- **Status:** Deferred until after v1
- **Decision:** The Agent stays Linux-only with eBPF and BTF (D-015). Wazuh's
  Windows registry, Windows event channel and macOS modules are not specced.
- **Why:** the capture core is eBPF-first; other platforms need a different
  sensor design.
- **Revisit:** after v1 ships on Linux.

---

## How to add a decision

Copy this block, take the next number, and keep entries short:

```
### D-0xx — <title>
- **Status:** Proposed
- **Decision:** <one paragraph>
- **Why:** <one or two bullets>
- **Consequences:** <which contracts/sections change>
```
