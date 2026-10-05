# Feasibility Spikes

**Status:** Draft v0 · 2026-10-01, results added 2026-10-03, S7's Chrome arm
2026-10-04 · these are the only build work allowed before the scope freeze
(D-061).

**12 of 12 run** (§3): S1, S3, S4, S7, S10, S11 and S12 pass; S2, S5, S6, S8
and S9 are partial. Every spike the gate names has been **run**, and S5 and S6 carry
the written fixes the F1–F12 mark allows them (§3.1 items 15–26).

**But the feasibility quarter of the gate is not met as written, and the one
clause that misses is F2.** `10-discovery/VALIDATION-PLAN.md` §1 requires "S1,
S2, S3 and S10 **pass**" and §4's Pass row requires "F1–F3 + F10 pass". S2 is
**partial** — its own mark says "laptop and Pi", the laptop half passes
comfortably and the Pi half is unrun because there is no Pi. S2 cannot borrow the
"pass **or have a written fix**" allowance either: that is granted to S5 and S6
only. And §1 ends "Never move a pass mark after seeing the result", so the gap
**cannot be closed by rewording the mark** now that the results are in — doing
that would turn a missed mark into a met one after the fact. It needs a decision
in the open: **D-078** sets out the three ways Ek can resolve it.

Nothing else is blocked. S4, S7–S9, S11 and S12 are all run and **none is named
in a gate clause**; S7's last open clause (Chrome) closed on 2026-10-05 when the
Chromium policy path was measured. So what the track lacks is **one piece of
hardware and one decision**, not more spikes — see §3.2 and D-078.

A spike is a small, time-boxed experiment that answers one question: **can
we build this, with the time and skills we have?** It's not product code.
Spike code lives in a `spikes/` repo or branch and is thrown away. What we
keep is the answer, written in §3.

Cagan (*Inspired*, ch. 21) puts this check next to the usability and value
checks, and before any spec is handed over. Spikes run **in parallel** with
the charter interviews. The engineer is the founder, so we keep it small:
about 1–3 days per spike.

## 1. Rules

- Each spike has one question, a method, a pass mark, a time box and an
  owner.
- When the time box ends, write down what we know, even if it's "unknown".
  Never extend silently.
- A failed spike is a good result. It changes scope before money and time
  are spent. Record the scope consequence.
- Measure on the **real target hardware**:
  - an ordinary or older x86_64 laptop, e.g. Ek's own Ubuntu laptop, as
    the low-end reference
  - a Raspberry Pi 4 on aarch64
  - a small VPS with 1–2 vCPU
- Numbers are judged against the budgets already in the specs. These
  spikes don't invent new budgets.

## 2. The spikes, in priority order

Priority is risk × how much v1 depends on the answer.

| # | Question | Why it's risky | Method | Pass mark | Time box | If it fails |
|---|----------|----------------|--------|-----------|----------|-------------|
| **S1** | Do aya eBPF programs (process exec/exit, TCP/UDP connect, DNS) load and pass the verifier on every D-015 platform? | Little Snitch for Linux reports verifier limits below kernel 6.12. D-015 promises 5.15+. | A minimal aya loader with the 3 probe types. Run on Ubuntu 22.04 (5.15), Ubuntu 24.04, Debian 12 (6.1), Fedora current, and Pi 4 (Ubuntu Server arm64 and Raspberry Pi OS). Check that BTF is present. | Loads and emits events on ≥ 4 of 5. Any failure has a known fix. | 3 days | Raise the kernel floor in D-015, and/or drop Raspberry Pi OS and recommend Ubuntu on the Pi. |
| **S2** | Can the capture layer stay inside its budget? | `03-agent/02-capture-core/SECTION.md`: < 1.5% of one core, < 40 MB RSS, p99 < 20 ms; Pi 4 < 4% | The S1 loader + ring buffer + `flood` fixture load (50k/s for 10 s) + a normal desktop day | Within budget on laptop and Pi; recovers within 5 s after the flood | 2 days | Cut default sources (syscall off), lower rate limits, or change the budget through a decision. |
| **S3** | Can we attribute every connection to the right program, including short-lived processes, containers and namespaces? | The Globe, per-program list and process rollup are only as good as this | Run `process_rollup`-style workloads: `curl` in a loop, a Docker container, a Flatpak app, a process that exits immediately | ≥ 99% of connections attributed with pid, exe and container id; no wrong attributions | 2 days | Show "unknown program" instead of guessing. Raise it as the top v1 technical risk. |
| **S4** | Can we block what users expect to block? | `response.block_ip` blocks addresses. Users may expect "block **this app**", as Little Snitch does. | nftables set blocking by IP and by domain; check whether a per-program block is practical (cgroup v2 socket matching) | IP/domain block applies in < 1 s and can be undone. The per-program answer is written down. | 2 days | Keep IP/domain blocking for v1 and test in interviews whether per-app blocking is a must (H4 tasks). |
| **S5** | Can the Tauri App render the live stream and the Globe smoothly from the Unix socket? | Rendering 1,000 events/s on an older laptop | Tauri v2 shell + `agent-client` over JSON-RPC + virtualized list + Globe with the `globe_session` and `destinations_mix` fixtures | 60 fps idle, ≥ 30 fps under 1k events/s, App RSS < 300 MB | 3 days | Batch and aggregate in the backend; lower Globe detail; reduced-motion as default on weak GPUs. |
| **S6** | Can SQLCipher keep up with the pipeline? | Encrypted writes at 5,000 events/s, plus queries for the UI | `encrypted-storage` prototype; batch inserts; WAL; measure the pipeline budget (p99 < 100 ms end to end) | Budget met; storage growth per day measured and written down | 2 days | Batch harder, store less by default (`storage-and-retention`), aggregate network events. |
| **S7** | Is per-app TLS inspection workable on a normal desktop? | CA trust stores (system, NSS for Firefox and Chrome), certificate pinning, HTTP/2 and HTTP/3 | Local proxy + generated CA; try Firefox, Chrome, `curl`, a pinned app | Works for browsers and `curl`; pinned apps fail **visibly**, not silently | 3 days | Move deep inspection after v1 (it's already opt-in, D-028). The Globe and metadata are still v1. |
| **S8** | Is a local model good enough for the "Explain" sentence, and can the model adapter (D-068) drive a 1B model (for example dolphin-1b-16k via Ollama on the reference laptop) through its constrained, prompted and none strategies? | Plain language is the core promise. A cloud model is opt-in only (P1). | Run the `sysupd_exfil` and `ssh_bruteforce` alerts through 2–3 small local models (e.g. through Ollama) and one cloud model. Rate correctness and plainness 1–5. | A local model scores ≥ 4/5 on both, in < 10 s on the reference laptop | 2 days | Template-based explanations for the top 20 alert types, with the LLM as an extra. AI stays optional (D-013). |
| **S9** | Can isolation-forest scoring and training run on a Pi? | `11-ml-engine` budget: scoring < 50 µs; training < 4 min on a Pi 4 | Train on `labeling_gate` (1,240 events) and score `sysupd_exfil` | Within budget; the fixture event scores below −0.50 | 1 day | Train only on laptop or desktop Agents, and copy models to the Pi. |
| **S10** | Can we ship one-command installs? | Cagan ch. 38: installation must be close to bulletproof | Build `.deb` + `.rpm` + systemd unit for `symbiotd`, and a Tauri `.deb`/AppImage. Install on clean VMs. | Clean install → protected in < 2 min with no prompts beyond sudo; clean uninstall | 3 days | Start with Ubuntu/Debian only. Document Fedora as manual. |
| **S11** | Can route probing (D-045) run without root abuse or long waits? | Opt-in active probing; rate limits; ICMP filtering | traceroute-style probes from the Agent to 20 destinations | p95 < 10 s per destination, rate-limited, clean audit entries | 1 day | Drop the hop chain from the 60-second demo, and revisit D-045 (accepted 2026-10-02) through a new decision. |
| **S12** | Can an attacker with root silently blind the Agent? | Every host agent has this limit. We must be able to state ours plainly. | Unload a probe, kill the daemon, edit the config (`self_tamper` fixture) | Each one leaves a visible trace (health strip, `unclean_stop`) | 1 day | Document the limit in `trust/SECURITY-OVERVIEW.md`. This is never a launch blocker by itself. |

**Total time box:** about 25 working days. **NEEDS EK:** weekly hours. With
about 10 hours a week this runs alongside the 6–8 week discovery window
only if S1–S6 come first and S7–S12 are done or deferred by week 8.

## 3. Results log

One row per spike when its time box ends. Raw numbers are copied verbatim
from each spike branch into `10-discovery/results/spikes/`; the spike branch
in the code repo is the source, those copies are not edited here.

**All twelve spikes have run** (2026-10-03). **Each row is graded against its own
pass mark in §2, not against "it worked."** Seven pass, five are partial. Nothing
is unrun; what remains unanswered is named in §3.2 and needs hardware or a
decision, not another spike.

| # | Date | Result (pass / fail / partial) | Key numbers | Scope consequence | Decision touched |
|---|------|-------------------------------|-------------|-------------------|------------------|
| S1 | 2026-10-03 (reproduced same day) | **pass** — 4 of 5 platforms, mark is ≥ 4 of 5 | All four probes load, attach and emit on 5.15, 6.1, 6.19 and 7.0. Load+attach 27–92 ms (±20–30% between runs — read as tens of ms). BTF present and large on every image. **No verifier rejection or BPF error in `dmesg` anywhere**, including 5.15 — corrected from "no BPF message at all", which was too strong. The premise (verifier limits below 6.12) did not reproduce. | D-015 needs **no change for x86_64**. Its **arm64 promise rests on nothing** and **Arch is claimed but untested**. `CAP_DAC_READ_SEARCH` is the load-bearing capability — see §3.1. | D-015 |
| S2 | 2026-10-03 | **partial** — laptop pass, Pi not run | Normal (~200 ev/s): **1.02%** of one core (budget 1.5%), p50 121 µs, p99 149 µs (budget 20 ms), RSS **13.7 MB** (budget 40 MB). Flood 50k/s for 10 s: 5.7% of one core, **zero drops**, recovery **652 ms** (budget 5 s). | The budget stands, but it is **not checkable as written**: per-event cost varies **6.6×** with event rate, so the spec must name a reference rate. Four additions in §3.1. The pass mark says "laptop **and** Pi"; the Pi half is unrun, so this row cannot read pass. | — |
| S3 | 2026-10-03 | **pass** | **166 of 166** connections attributed, **0 wrong** (mark ≥ 99%, no wrong attributions). 100% on all four hard cases: `curl` loop, immediate-exit process, own network namespace, fork-without-exec. Two gaps found and fixed in-spike: `docker run --rm` cgroup resolution **1/5 → 5/5**; processes that exec'd before the agent started **0% → 100%**. | No decision. Attribution must be joined **in the kernel at connect time** — reading `/proc` when the event arrives fails exactly the cases this row exists to test. Four spec additions in §3.1. | — |
| S10 | 2026-10-03 | **pass for the Agent**; the App package is not started | Clean install → protected in **8.9 s** (Debian 12), **12.9 s** (Ubuntu 22.04), **51.5 s** (Fedora 44) against a 120 s budget, **no prompts**; purge/erase leaves nothing on all three. Runtime capabilities match the documented keep-set exactly. `systemd-analyze` **7.9 EXPOSED**. | Found a would-be shipping bug: `symbiot status` cannot read its own state directory as a normal user → **D-071**. Unit hardening → **D-072**. Three more additions in §3.1. The row names the App `.deb`/AppImage too; that half is unanswered. | D-071, D-072 |
| S4 | 2026-10-03 | **pass** — 7 of 7 checks on both kernels | **A rule is live when `nft` returns, and `nft` returns in 2 ms** — three orders of magnitude inside the "< 1 s" mark; undo 13–27 ms. **Per-program blocking works**: `socket cgroupv2 level 1` blocked only the program in the cgroup (12 blocked vs 0 outside, 20 successes outside) and is **inherited by forked and exec'd children**. Identical on **5.15** and 6.1. 10,000-element set insert in 18–19 ms. | **The per-program answer the row asks for is yes** → **D-075** (`response.block_program`), which also justifies D-072 withholding `ProtectControlGroups`. But a blocked connection **hangs**: `reject` and `drop` are indistinguishable to the app (both time out) while the cgroup match refuses immediately → **D-076**. Domain blocking is resolve-then-set only — nftables cannot match a name — and needs a refresh story (§3.1 item 29). | D-075, D-076 |
| S5 | 2026-10-03 | **partial** — frames and transport pass, memory misses | **58.8 fps (a 60 Hz vsync) in every configuration** — 1,000 ev/s, 500 endpoints, ~4,070 live arcs, bundling off, 2,000 endpoints, 90 s continuous. Globe **0.43–1.59 ms** and list **0.03–1.32 ms** of a 16.67 ms frame: **5.0–16.6% of the budget**. Transport over a real Unix socket: ~1,000 ev/s in ~1,700 batches, 0 inject failures. **Memory 357 MB PSS / 571 MB RSS at 1,000 ev/s against < 300 MB**; met only at idle (215 MB) and at S2's 200 ev/s rate (256 MB). | **Nothing threatens D-003** — the engine has ~6× the headroom it needs. But: measured in real WebKitGTK 2.52.6, **not in Tauri** (its `-dev` headers are absent here), so the memory figure must be re-taken under Tauri. Four consequences in §3.1 items 21–26, the first being that `agent-client` must not read the socket on the UI thread — doing so gave **1 frame in 25 s**. | D-003 (unchanged) |
| S6 | 2026-10-03, **§6 cardinality re-measured 2026-10-05** | **partial** — the question answers yes, the "budget met" clause does not | SQLCipher sustains **4,981 ev/s, 0 drops, p99 21.9 ms** (budget 100 ms) and costs **no disk space**. **The index set is the cost, and that gap survives the noise**: on the HDD, 5,000 ev/s offered gives **4,754–4,768 ev/s at 0% shed without the ten indexes** and **584–1,514 ev/s at 7–33% shed with them**. The default `wal_autocheckpoint` on the commit path costs **p99 439 ms at 200 ev/s**. Storage **1,261 B/event**. Behaviors 1, 2, 3, 8 pass; **§7 now exercises behavior 6's size cap and it does not hold** — `DELETE` returns 0% of the disk (item 62). | **SQLCipher is not the obstacle; the mandated index set is** (§3.1 item 19), and §6 sharpens why — cost tracks the **number of B-trees, not key cardinality**: bounding destinations to realistic values moves CPU 9.09 → 9.06 core-%/1k on tmpfs, inside a 0.3-point noise floor, because repeating destinations helps one index in ten. **§6 also retired the headline figure**: "613 ev/s" is one sample from a distribution with a **2.4× spread** (the same config measured 1,502 then 619), so §4.6's "most likely pessimistic" caveat is **untested, not retired** → new **item 61**. Three budget lines still cannot be met by tuning: the pipeline CPU budget vs encryption → **D-073** (unaffected by §6, it rests on tmpfs-stable CPU); the retention default (5 GB = **5.5 h**) → **D-074**; the index set itself is a contract change. | D-073, D-074 |
| S7 | 2026-10-03, Chrome arm 2026-10-04, **Chromium policy arm 2026-10-05** | **pass** — 12 of 14 checks; all three clauses met | curl gets the origin's body back through an intercepting proxy on **system trust alone**, and the proxy sees the plaintext. **`curl --pinnedpubkey` refuses with exit 90** and a control proves the pin is good. **HTTP/2 survives** — `h2` end to end. **Firefox 153.4esr works** from its own profile NSS db, 0 handshake rejections. **Chromium 154 refuses the CA from the NSS user db** (`net_error -202` = `ERR_CERT_AUTHORITY_INVALID`) **and accepts it from a `CACertificates` managed policy** — measured with the NSS entry deleted (`0` left in the db) and a **control that removes the policy and loses the trust again**, so the pass is attributable to the policy and not the system store. Cost ~an order of magnitude per request (83–111 ms against 7–10 ms over four runs); **EC mints 4–10× cheaper than RSA-2048**. | **Workable, and pinned clients fail cleanly.** The scope consequence is that `tls-interception` owns **three trust paths**, not the one the spec names: system store, **per-Firefox-profile** NSS, and a **root-owned, per-vendor managed-policy file** for the Chromium family (items 47 and 60) — two of the three system-wide, which is not the act D-028's consent currently describes. Two risks outrank the rest: **HTTP/3 bypasses the design entirely** (item 49), and **turning interception off is wholly unmeasured** (item 51) with three stores to clean, one surviving profile resets. Also the **ALPN order is a requirement** (item 48) and **EC leaves** (item 50). | D-028 |
| S8 | 2026-10-03 | **partial** on the row as written — no raw model passes — but **the adapter does** (§6 of its write-up) | **Lenient** (both scores ≥ 4 on one alert): met — Llama-3.2-1B, `none` strategy, plainness **5**, correctness **5**, **1,732 ms**. **Strict** (both alerts, same model and strategy): **not met by any model**. The same model scores **5/1** on `ssh_bruteforce`, dropping the 57 failed passwords and the success. Latency is a non-issue: **1.0–4.0 s** against 10 s, CPU-only. Validity by strategy: constrained **4/4**, prompted **2/4**, `none` **4/4**. | **`none` is the only strategy that works, exactly as D-068 predicted** — so it should be where Explain *starts*, not the last resort (§3.1 item 52). **Schema validation cannot detect a worthless answer**: `constrained` was 4/4 valid while emitting `{"what":"it","why":"it","do":"it"}` (item 53 — the most important finding here). **The deterministic template beats both models** at 0 ms (item 54). The 0.5B **invents threats** (item 55). No cloud model, deliberately (item 56). **§6 then implemented the fix and measured it: substance checks in D-068's ladder meet the quality bar on every alert and model but cost 16.8 s against a 10 s budget; built template-first with one model call it passes both bars on both models at 3.3 s worst — so the ADAPTER is good enough even though no model is** (item 57). | D-013, D-022, **D-068** |
| S9 | 2026-10-03 | **partial** — every budget met on the laptop, but the row asks about a **Pi** and there is none | Training 200 trees on 10k events: **3.5 ms** against a 60 s laptop / 4 min Pi budget (95.9 ms even with the subsample removed) — `sample_size = 256` means dataset size barely enters the cost. Scoring p99 **11.62 µs** against **50 µs**; **with feature extraction included the total is 14.98 µs, a 3.34× margin** (§6 of its write-up). RSS 5.0 MB of 100 MB. `sysupd_exfil` scores **−0.7309** (needs < −0.50); flagged rate 4.11% against 4.00% contamination. | **Training is a non-issue; scoring on a Pi is the real question** and 4–6× is exactly the Cortex-A72 ratio that flips it. Fixable with a dial the spec has: scoring is linear in trees (~46 ns each) and **detection quality is flat from 25 to 400 trees**, so 50 trees gives a 20× margin for no measurable loss (§3.1 item 43). Also: the training budget is ~5 orders of magnitude loose (item 44), and **`11-ml-engine` defines no feature vector at all** though the budget and the −0.50 criterion both depend on one (item 45). | — |
| S11 | 2026-10-03 | **pass** — 6 of 6 checks on both kernels | **Route probing needs no capability at all**: with every capability dropped from the bounding set, UDP + `IP_RECVERR` traced **20 of 20** destinations, identically to root. Raw sockets correctly refused (`EPERM`). p95 **0.30 s** (6.1) / **0.61 s** (5.15) against a 10 s mark. Rate limit enforced (20 probes at 60/min took 19.3 s); **100 of 100 audit entries valid** with the `symbiot_self` label. | **Closes the `CAP_NET_RAW` gap S1 left open** — for the default `udp` method the keep-set needs nothing added (§3.1 item 38). But `routes.method = icmp` is **not portable** → **D-077**. And the pass mark measures the probe, not the wait: at the default 6 probes/min a destination waits **10 s** for its slot, and 300 destinations take **50 minutes** (items 39–40). D-045's privacy review is untouched. | D-045, **D-077** |
| S12 | 2026-10-03 | **pass** — 7 of 7 checks on both kernels, plus **five recorded limits** | **Root cannot silently remove the probes**: `bpftool link detach` on each of the four perf_event links returns **"Operation not supported"**, and disabling the tracefs event does nothing (aya attaches via `perf_event_open`). Config edits and binary replacement emit `self_tamper` within 2 s; `kill -9` leaves no clean marker so the next start is tagged `unclean_stop`. | Blinding Symbiot means **stopping** it, and that is recorded — a defensible promise for the trust docs (§4.4). But five limits must be *stated*: root can destroy the local evidence; **behavior 2 is not implementable as written** (ptrace stops the target, so a check inside it never runs — §3.1 item 33); behavior 1 cannot name the actor by polling; **SIGSTOP blinds it for a window no behavior covers** (item 35); and ETXTBSY, not Symbiot, blocks in-place binary patching. | — |

Raw numbers. Each write-up below is a verbatim copy of its spike's
`RESULT.md`, and the **raw measurement logs every figure in it comes from** are
under `10-discovery/results/spikes/logs/<spike>/`, also copied verbatim, each
with a `PROVENANCE.txt` naming the branch and commit it came from. The spike
branch in the code repo is the source; neither copy is edited here.

Raw numbers:

- `10-discovery/results/spikes/S1-ebpf-load.md` — code at `spikes/S1` 966a1d6 (reproduced; see its §6)
- `10-discovery/results/spikes/S2-capture-budget.md` — code at `spikes/S2` 876da9f
- `10-discovery/results/spikes/S3-attribution.md` — code at `spikes/S3` 015c396
- `10-discovery/results/spikes/S10-install.md` — code at `spikes/S10` 0054640 (reproduced; see its §6)
- `10-discovery/results/spikes/S6-sqlcipher.md` — code at `spikes/S6` 03fa189
- `10-discovery/results/spikes/S5-app-render.md` — code at `spikes/S5` 36d7de8
- `10-discovery/results/spikes/S4-blocking.md` — code at `spikes/S4` 124f606
- `10-discovery/results/spikes/S12-self-tamper.md` — code at `spikes/S12` c340fbe
- `10-discovery/results/spikes/S11-route-probing.md` — code at `spikes/S11` 0f10ab1
- `10-discovery/results/spikes/S9-isolation-forest.md` — code at `spikes/S9` bdbfaa2
- `10-discovery/results/spikes/S7-tls-inspection.md` — code at `spikes/S7` a868df9 (Chrome arm added; see its §2.5)
- `10-discovery/results/spikes/S8-local-llm.md` — code at `spikes/S8` d1c9641

### 3.1 Spec changes these spikes owe

**Not applied.** A spec is build-ready only while its increment is active
(`00-foundation/definition-of-ready.md`) and no increment is, so these are
recorded here and applied through `prompts/planning/spec-refresh.md` when
their increment is pulled. Nothing below is a spec rewrite made on the side.

**From S1 — `03-agent/01-runtime/process-and-privileges`**

1. Behavior 3's keep-set **is sufficient** — every probe attaches with no
   root. What is missing is **why `CAP_DAC_READ_SEARCH` is in it**: a
   name-based tracepoint attach reads an id file under
   `/sys/kernel/tracing`, which is `0700 root`. Remove the capability and
   the process probes break with an error that does not explain itself.
2. Raw tracepoints (`BPF_PROG_TYPE_RAW_TRACEPOINT`) attach through `bpf()`
   and never touch tracefs, so they would drop that dependency entirely. An
   **optimisation to consider** when the capture core is built, not a defect.
3. The `CAP_NET_RAW` mismatch stands and is unrelated to the above: route
   probes need it and the keep-set does not contain it. Still open.

**From S2 — `03-agent/02-capture-core`**

4. `SECTION.md` must **name the reference event rate** for "< 1.5% of one
   core". The same code measures anywhere from 0.2% to over 2% depending on
   rate; this spike used 200 events/s sustained.
5. `performance-budget` behavior 5 must **name the instrument**:
   `kernel.bpf_stats_enabled` plus the process's own `utime+stime`.
   Wall-clock A/B is unusable per run.
6. Record that **`p50 < 1 ms` forbids wakeup coalescing.** It, not CPU, is
   the binding constraint. A future "make capture cheaper" task will reach
   for `BPF_RB_NO_WAKEUP` and find it blocked; relaxing p50 to ~5 ms buys
   about 2× CPU, and that is a decision, not an implementation choice.
7. State that the per-source limit is **approximate (±10%)**: per-CPU
   buckets of `eps / ncpu` delivered ~4,550/s against a 5,000/s target,
   because load is not even across CPUs.

**From S3 — `03-agent/02-capture-core`**

8. `ebpf-network` behavior 1 must say **where the process name comes from**:
   joined in the kernel at connect time, against a cache primed from `/proc`
   at startup and maintained by exec **and fork**.
9. **Add fork inheritance explicitly.** Nothing requires it today, and
   without it every fork-without-exec connection is unattributed — 50 of the
   connections in this spike, and every forking server in real life.
10. Rewrite `ebpf-process` behavior 7: the cgroup id is captured with the
    event and resolved through a cache populated at `cgroup_mkdir`, because
    the cgroup directory may already be gone. Say what a container id is
    (64-hex, or a known runtime prefix) so nobody ships a 12-hex heuristic.
11. Say **when "unknown program" appears**: an unprimed cache after restart,
    and LRU eviction under heavy process churn. Both are bounded; name them.

**From S10 — `03-agent/13-cli-and-packaging/install-and-service`**

12. Behavior 2 must say the preflight runs in **`preinst`/`%pre`, before any
    file is unpacked** (the binary does not exist yet), and that
    `symbiotd --preflight` carries the same check for `symbiot doctor`. Add a
    test for the abort path.
13. Behavior 4 must **define removal for rpm and Arch** — dpkg's
    remove/purge split does not exist there. Either accept that erase deletes
    data, or keep it and document how a user removes it.
14. Behavior 3 → **D-072**. Status over the socket → **D-071**.

**From S6 — `03-agent/01-runtime/encrypted-storage` and `storage-api.md`**

15. **WAL checkpointing must not run on the commit path.** Set
    `wal_autocheckpoint=0` and run `wal_checkpoint(PASSIVE)` from a dedicated
    thread. Left at SQLite's default this misses the 100 ms latency budget at
    **200 events/s** — p99 439 ms, commit p99 303 ms — and costs 5.9× the
    throughput at 5,000 ev/s. It is one pragma and it is in no spec.
16. **The WAL needs a ceiling and a stated behavior at it.** Unchecked it
    reached **666 MB in 25 s**; even with a background checkpointer it peaked at
    **1.29 GB** on a rotating disk, because one PASSIVE checkpoint there takes
    up to 4.8 s. Behavior 7 covers the data volume below 2% free; nothing covers
    the WAL getting there first. A blocking `wal_checkpoint(TRUNCATE)` above a
    configured size is the obvious answer and is a deliberate latency spike, so
    it should be specced rather than discovered.
17. **`synchronous=NORMAL`, and say why.** `FULL` gives a p99 of **19.8 s** on
    this disk. NORMAL under WAL risks losing the last commits on power loss but
    not corruption, which is all behavior 8 promises and was verified by the
    `kill -9` test. The durability limit that buys belongs in
    `80-go-to-market/trust/SECURITY-OVERVIEW.md`, stated plainly.
18. **Batch size belongs in config, defaulted to about 100.** It is the
    latency/throughput dial: batch 100 was the only value inside the p99 budget
    (40.8 ms vs 155 ms at 500), at a cost of 18% throughput.
19. **`storage-api.md` §4's indexed set is the single most expensive line in
    the storage design and should be justified per field.** Ten single-column
    indexes on high-cardinality keys cost 14–23× WAL write amplification on a
    753-byte event and **44 points of core CPU with disk I/O removed entirely**.
    The contract says "minimum". Cheapest fixes first: drop the low-cardinality
    ones (`event.category`, `event.type`, `event.module`,
    `symbiot.labels.training`, the last non-null on 3% of events); replace
    per-field indexes with composites matching real queries (`(pname, ts)`,
    `(dip, ts)`); or index a rollup rather than the hot append path. **How far
    it can be cut depends on the App's real query set, which does not exist
    yet** — so this is a contract change to make during `spec-refresh.md`, and
    it should be re-measured first against a real capture from S3, because this
    spike's synthetic high-cardinality keys are probably pessimistic.
20. **Startup.** Opening the store cost **0.44–1.00 s** on x86 — of which
    ~375 ms is SQLCipher's PBKDF2 and most of the rest is `CREATE INDEX` on an
    empty database — against a `< 2 s` startup-to-ready budget on a Pi 4. Worth
    a real figure when the Pi exists; `PRAGMA kdf_iter` is tunable at a stated
    security cost.

**From S5 — `02-backend/01-agent-connections/agent-client`, `globe`, `event-stream-view`**

21. **The socket must not be read on the UI thread, and events must reach the
    webview in batches.** Nothing in `agent-client` says where the connection is
    read, and the obvious reading gave **one frame in 25 seconds** while all
    24,990 events arrived and were injected in 2 batches — the renderer was
    never the bottleneck, the host was holding the thread. Specify: read on its
    own thread or with async I/O, and hand events to the webview **on an
    interval, never one message per event**, the interval configurable and
    defaulted to ~16 ms. Measured: 1 ms batching (20,897 injections) costs
    *more* than 50 ms (558).
22. **`globe` behavior 7's 150-arc threshold and behavior 4's arc lifetime must
    be specified together.** With the ~4 s lifetime, 150 arcs is reached at about
    **38 connections/s**, so at S2's measured 200 ev/s there were **806
    simultaneous arcs** and bundling was active in every run. The density ring
    is the *normal* view and single flowing arcs are the quiet-machine case —
    the reverse of how the two behaviors read. This is a design decision, not a
    performance one: **H11/H7 in `VALIDATION-PLAN.md` expect the Globe to be the
    "aha" moment**, so either the threshold rises (it can: bundling off cost only
    0.64 ms more), or the lifetime shortens, or the ring is designed as the hero
    state.
23. **`event-stream-view` behavior 1 should say the throttle is for legibility,
    not frames.** Rendering every event into the virtualized list costs 0.920 ms
    against 0.234 ms throttled — both noise against 16.67 ms. Say so, or someone
    will later "optimise" by raising `ui.event_rate_sec`. Separately, "at most one
    row per `ui.event_rate_sec`" reads as one row per 3 seconds; if events *per*
    second was meant, the name and the sentence disagree.
24. **The S5 row's "App RSS < 300 MB" must name RSS or PSS, and be measured with
    a webview in it.** WebKitGTK's three processes share heavily, so RSS double
    counts: 571 MB RSS against 357 MB PSS for the same run. And **216 MB PSS is
    the floor just to have a webview open** — 72% of the budget before the App
    does anything. Either name PSS, or raise the number. *This is the third
    budget in a row set without measuring its own floor, after S2's capture
    budget and S6's pipeline budget (§3.1 items 4 and D-073).*
25. **Performance checks on this view must measure work per frame, not fps.**
    Frame delta is pinned by vsync: the first matrix read exactly 59.9 fps for
    every configuration — 150 endpoints and 1,000, bundling on and off, idle and
    1,000 ev/s — and was worthless. Per-frame draw cost against 16.67 ms is also
    the only honest way to reason about a Pi without one.
26. **The measured globe is simpler than the specced one.** It is canvas 2D with
    a graticule stand-in, not WebGL with bundled Natural Earth coastlines, so the
    real view strokes more paths per frame and **0.70 ms is optimistic**.
    Re-measure with the real geometry before spending the headroom.

**From S4 — `03-agent/08-response-modules/response`, and the harness**

27. **A blocked connection must fail visibly, not hang** → **D-076**. Measured,
    `reject` and `drop` are indistinguishable to the application (both a connect
    timeout) for `ip daddr` matches, while the cgroup match refuses immediately.
    The plain-language layer should say what the user will see inside the blocked
    app, because "it will hang" and "it will say it cannot connect" are different
    promises.
28. **Per-program blocking is practical** → **D-075**. The consequence to carry
    into the spec is that the hard part is *not* nftables: the Agent must move a
    running process into a cgroup it owns, taking it out of its systemd scope,
    and that interaction is unexamined. Note in **D-072** that its withholding of
    `ProtectControlGroups` is now justified by a measurement.
29. **"Block by domain" needs a refresh story.** nftables cannot match a name, so
    the only implementation is resolve → set → keep fresh. The set half is cheap
    (10,000 addresses in 19 ms); unspecified are who re-resolves and how often,
    the window between a DNS answer and the set update, and whether the block
    hooks the DNS answers `capture.dns` already sees — which is the obvious
    design given S3 and is in no spec. IPv6 sets are untested. Until that is
    written, "block by domain" over-promises.
30. **`response.block_ip` should refuse, or warn, when asked to block an address
    bound to a local interface.** A reject rule on such an address also kills
    traffic whose *replies* are addressed to it. This surfaced as a test artifact
    in S4 but the edge is real.
31. **Blocking an already-open connection is untested.** S4 only prevented new
    connections, and the common case is a user blocking something that is
    talking *right now*. Whether existing flows are cut or merely prevented from
    reopening is unmeasured and is what the user will judge the feature on.
32. **The guest harness is committed now** (`spikes/S4/run-guest.sh`): a qcow2
    overlay per run, an `xorriso` NoCloud seed, user-mode networking, no host
    root. It was missing for S1 and S10, whose own harness lived in a session
    scratchpad, so neither result could be reproduced as its write-up describes.
    **S1 is now reproduced against it** (2026-10-03): 4 of 4 probes attach with
    `pass: true` on both cached x86_64 images, and the **BTF sizes match the
    recorded values to the byte**, confirming the same kernels. Two things came
    out of re-running it: `load+attach` varies 20–30% between runs, so S1's
    figures are "tens of milliseconds" rather than precise; and S1's claim of "no
    BPF or verifier messages at all" **was too strong** — Debian 12 prints three
    benign informational BPF lines at boot, and the claim that holds is *no
    verifier rejection or BPF error* (0 on both images). S1's §6 records the
    correction. **S10 is now reproduced too** (2026-10-03, its §6): every verdict
    holds — the capability set matches `process-and-privileges` behaviour 3
    **exactly** (all ten, and notably no `cap_net_raw`), D-071 reproduces word for
    word, and 7.9 EXPOSED plus the clean purge both reproduce — but its **install
    figure does not**: 8.9 s recorded against **1.1 s measured**, with the same
    command and the same definition of protected. Both are far inside the 120 s
    budget so the verdict is unaffected. The lesson from both re-runs: **the
    verdicts in these spikes are robust and the timing figures are not**, because
    the method was not written down precisely enough to repeat. Where a number
    matters, the spec should say **how it is measured** — the same defect S2, S6
    and S9 each found in a different budget. Fedora 44 was not re-run for either
    spike, and S10's 51.5 s Fedora figure has the most room to be wrong.

**From S12 — `03-agent/01-runtime/self-protection` and the trust docs**

33. **Behavior 2 is not implementable as written.** "A `ptrace` attach … emits a
    `syscall/admin` event" cannot be done by a check inside the traced process:
    `PTRACE_ATTACH` **stops** the target, so the check never runs. Measured, it
    was visible only as a 3,016 ms unexplained gap. Rewrite it to say the
    observation happens in an **eBPF hook on the syscall**, which the Agent
    already has the machinery for. Note also that `process_vm_readv` does *not*
    stop the target, so the behavior's two halves are different problems and it
    currently treats them as one.
34. **Behavior 1 cannot name the acting process if the change is found by
    polling** — nothing holds the file open by the time we look. Either say the
    actor is best-effort and may be unknown, or require fanotify (`FAN_MODIFY`
    carries the pid) or an eBPF hook. Add a **debounce** too: one unlink-and-
    replace produced two `self_tamper` events because the poll caught the file
    mid-copy.
35. **New behavior: notice your own silence.** Nothing in the six behaviors
    covers being stopped, frozen or starved. `SIGSTOP` for 4 s blinded the agent
    completely — no files touched, nothing killed, no probes removed — and was
    visible only because the spike timed its own loop and reported a 3,241 ms
    gap. Propose: the Agent reports a gap in its own event drain above a
    threshold as `agent/error` tagged `capture_gap`, and the health strip shows
    the window it cannot account for. This covers SIGSTOP, the cgroup freezer,
    OOM stalls and scheduling starvation at once, it is nearly free in a loop S2
    showed is wakeup-bound, and it is the only one of S12's limits with a clean
    fix.
36. **`80-go-to-market/trust/SECURITY-OVERVIEW.md` needs the plain statement
    this spike exists for**, and it is needed **now** — the trust docs exist
    today even though `self-protection` is in the return queue. The defensible
    version, all of it measured: Symbiot detects tampering with its files,
    config and lifecycle and reports an unclean stop; root **cannot** silently
    remove its kernel probes, so blinding it means stopping it and that is
    recorded; root **can** destroy the local records afterwards and **can**
    freeze it for a window, which Symbiot reports but cannot reconstruct. Nothing
    stored only on the machine survives root on that machine — true of every host
    agent. The honest promise is *"you will see that something happened and when,
    even if the detail is gone"*, and that sending events off-machine would change
    it but contradicts P1, which is a deliberate trade worth naming.
37. **The strongest claim is now verified on both kernels** (closed 2026-10-03).
    "Root cannot detach the probes" initially rested on 6.1 only, because Ubuntu
    has no `bpftool` package — it lives in `linux-tools-$(uname -r)`. With that
    installed, 5.15 gives the same refusal, so the trust statement in item 36
    stands on both supported kernels. What remains open is narrower: the refusal
    is a **kernel** capability rather than a tool limitation, so it should be
    re-checked if the kernel floor in D-015 moves.

**From S11 — `03-agent/01-runtime/process-and-privileges` and `hop-path-routes`**

38. **Close S1's capability gap, and say why UDP is the default.** S1 left
    "route probes need `CAP_NET_RAW`, which the keep-set does not contain" as a
    real gap. Measured, **it does not** for `routes.method = udp`: a UDP socket
    with `IP_RECVERR` traced every destination with all capabilities dropped. Add
    a line to the keep-set note stating that, and stating that it is *why* UDP is
    the default — otherwise someone reimplements it with `SOCK_RAW` and quietly
    puts `CAP_NET_RAW` back in the keep-set.
39. **The 10 s pass mark measures the probe, not the wait.** The probe takes
    0.3–0.6 s, but `routes.max_probes_per_min` defaults to **6** — one every 10
    seconds — so a destination's real latency sits **exactly at** the mark. At
    that rate the 300 destinations in the `destinations_mix` fixture take **50
    minutes** to map. This is correct, unobtrusive behaviour, but nothing says
    it: `globe-panels` needs a distinct "route not measured yet" state (different
    from behaviour 4's `*`, which means measured-but-silent), the plain-language
    layer should say hop chains fill in gradually, and the H4 tasks should check
    whether a half-filled Globe reads as broken. It also settles the row's own
    fallback: **a hop chain cannot be in a 60-second demo** at the default rate —
    six destinations at most — so the demo shows the `route_hops` fixture or
    drops the chain.
40. **Budget the timeout, not the hop count.** Per-destination worst case is
    `silent_hops × probe_timeout`, measured: 8 silent hops → 0.303 s, 12 → 0.606
    s. `hop-path-routes` has **no timeout key**; add `routes.probe_timeout_ms`
    and state the worst case as `max_ttl × timeout`. At 30 hops and a 1 s timeout
    that is **30 s, which exceeds the pass mark**, so one of the two must be
    bounded deliberately rather than by accident.
41. **`routes.method = icmp` is not portable** → **D-077**. Debian 12 refuses
    ICMP datagram sockets to every uid including root (`ping_group_range` is the
    empty range `1 0`); Ubuntu 22.04 allows them to everyone. The Agent must not
    change that sysctl.
42. **S11 answers the engineering question only.** D-045 is Accepted "(the
    privacy review is still to be done before route probing ships)", and nothing
    here touched behaviour 1 (default off), behaviour 6 (skip while the Kill
    Switch is engaged, capture is paused, or on metered connections) or behaviour
    7 (the human-only switch and the "ROUTE PROBES ON" badge) — which are exactly
    the behaviours the privacy argument rests on. **The spike passing is not
    evidence that D-045 is safe to ship.**

**From S9 — `03-agent/11-ml-engine`**

43. **Make tree count the Pi dial, or lower the default, and say at what tree
    count the 50 µs budget applies.** `model-training` behaviour 1 hard-codes
    `trees = 200`. Measured, that is the difference between a **4.3×** and a
    **20×** margin against the only budget that could miss on a Pi, with **no
    measurable detection cost**: across 25 → 400 trees the `sysupd_exfil` score
    moves by 0.02 and the flagged rate not at all. Either make `trees`
    platform-aware (the install preflight from S10 already knows it is Pi-class),
    or default to 100 (9.4× margin), or state plainly that Pi scoring is
    unverified. And `anomaly-scoring` behaviour 1's "< 50 µs" must name a tree
    count — the number is meaningless without one, the same defect S2 found in the
    capture budget and S6 in the pipeline budget.
44. **Restate the training budget against the real cost model.** "200 trees on
    10k events < 60 s" implies cost scaling with dataset size; with
    `sample_size = 256` it does not — 1,240 events and 10,000 events both cost
    ~3 ms. A budget ~17,000× looser than reality would not catch a regression
    that made training 100× slower. Restate it as a function of
    `trees × sample_size` and note that dataset size affects only the one-time
    feature extraction.
45. **`11-ml-engine` must define its feature vector.** Nothing in the section
    enumerates one — only "the hour feature" and "rarity counters" in passing —
    yet the 50 µs budget depends on how many there are, the "below −0.50"
    acceptance criterion depends on what they are (a different set gives
    `sysupd_exfil` a different score and the criterion becomes untestable), and
    `ml.features_ref` plus `features.version` are already referenced by
    `anomaly-scoring` behaviour 1 and `dataset-gate-and-export` behaviour 3. **This
    is the biggest gap in the section** and it blocks its own acceptance criteria
    from meaning anything.
46. **The 50 µs budget is "per eligible event" but only the forest traversal was
    measured.** Feature extraction — including the 50k-process LRU rarity lookups
    of `anomaly-scoring` behaviour 4 — is not in the 11.62 µs, so the true
    per-event cost is higher than any figure in S9, and the 4.3× margin is
    optimistic. Measuring extraction is the first thing to add.

**From S7 — `03-agent/09-traffic-and-privacy/tls-interception` and D-028**

47. **Name all three trust stores, and the removal path.** Browsers do **not**
    use the system store, and they do not all use the same alternative. Measured,
    there are **three independent trust paths with three different mechanisms**:
    the system store (`update-ca-certificates`), a **per-profile** NSS database
    for Firefox (`certutil -d sql:…`), and an **enterprise policy** for
    Chromium-family browsers, which `certutil` cannot supply (item 60). The spec
    mentions one. It must say all three are in scope or that browsers are out of
    scope for v1 — but **not** that "browsers use NSS", which is the plausible
    half-truth that cost S7 a verdict for a day. It must also say that the Agent
    writes into a user's browser profile (an intrusive per-user act that needs
    D-028's human-only consent), and say **how the CA is removed** from each
    store when inspection is switched off.
48. **Specify the ALPN rule — the obvious implementation is wrong.** An
    intercepting proxy must negotiate ALPN **upstream first** and offer the client
    only what upstream accepted. Doing it the other way round (offer `h2`, then
    find upstream speaks `http/1.1`) relays HTTP/2 frames to an HTTP/1.1 server
    and **every request fails with an empty reply**, looking like a server fault
    rather than the proxy. This is in no spec and it cost a run to find.
49. **D-028 needs a position on QUIC / HTTP/3.** Interception as designed
    **cannot see QUIC at all** — it never sends CONNECT. The options are: block
    UDP/443 so clients fall back to TCP (active interference with traffic the user
    did not ask Symbiot to touch, and it breaks QUIC-only services); let QUIC pass
    uninspected (the Deep Inspection Console then shows an incomplete picture and
    must **say so**); or inspect QUIC, which is far larger than this spike.
    **Recommend the second**, since it neither interferes nor misleads. Today the
    decision is silent on the protocol carrying a large and growing share of
    browser traffic.
50. **Use EC leaves, and pre-generate a key pool.** First-visit latency is the
    most visible cost of interception, and it is dominated by key generation:
    **RSA-2048 237 ms against EC P-256 28 ms** for the same security level, an
    8.5× reduction for a one-line change.
51. **Turning interception off is wholly unmeasured.** This spike only turned it
    on. Nothing verified that removing the CA from both stores restores the
    previous state, that in-flight connections survive the switch, or that a
    half-removed CA cannot linger. For a feature whose whole premise is opt-in,
    **the off switch is as load-bearing as the on switch** — and a CA left behind
    in a browser profile is a lasting weakening of that user's security.

**From S8 — `02-backend/02-ai-engine/model-adapter` and D-068**

52. **Make `none` the starting strategy for Explain on small models, not the
    floor.** Measured, it is the only strategy that reliably validates and the
    only one that produced a correct *and* plain sentence — exactly what D-068
    predicted when it said "the App gathers the facts and the model only writes
    the wording". D-068 lists it last. For any model under ~3B it should be
    first, with stronger strategies an optimisation to try per model rather than
    a ladder to climb down. **Also re-order the ladder**: the text protocol
    validated 2/4 against constrained's 4/4, so "constrained → text → none"
    degrades into something *worse* before it reaches something better.
53. **"Validated" must mean more than "matches the schema."** D-068 says every
    call is "validated, repaired once, then degraded… nothing unvalidated runs".
    A JSON-schema validator passes `{"what":"it","why":"it","do":"it"}`, which the
    1B model actually emitted while scoring 4/4 on schema compliance. The spec
    needs a **substance check** beside the shape check, and all three parts are
    cheap and deterministic: a minimum length and distinct-word count; the alert's
    required facts must survive the rewording (the App already has them, so it can
    check); and the plain-language guide's own rules, which are mechanically
    checkable and would have caught the 0.5B's "virus or malware" automatically.
54. **Say that the template is the product and the model is the polish.** D-068's
    "Explain has deterministic templates for the common alert types" is
    understated: the template scored **4–5 plainness and 5/5 correctness at zero
    cost and zero risk**, better on average than either model. State the order —
    template first, a model only to reword a template that exists, and only when
    its output passes the substance checks. That also makes **D-013 (AI optional)**
    real: with templates carrying Explain, a machine with no model loses polish,
    not function.
55. **Gate the model-capability profile on honesty, not just capability.** The
    0.5B wrote "likely a virus or malware" for an alert with no IOC match, and
    inverted a brute-force into a successful login with a known password. A model
    that manufactures certainty the evidence does not support is worse than no
    model in a security tool — plain-language rule 5 exists for exactly this. A
    model failing an honesty check on the eval set should be ineligible for
    Explain **at any size**.
56. **The cloud comparison the row asks for needs Ek's decision first.** It means
    sending a real alert — a program path, a destination address, machine state —
    to a third-party API, which P1 forbids by default and D-013 makes optional.
    It was deliberately not done. When it is, it needs a named provider, a
    statement of what may leave the machine, and a **synthetic** alert rather than
    a real one.

57. **The adapter is the unit that has to be good enough, and it passes — built
    template-first.** S8 §6 implemented item 53's substance checks and measured
    the result rather than recommending it. With them in D-068's ladder, the
    **quality bar is met on every alert and every model** (4–5 plainness, 5/5
    correctness), because the checks catch exactly the failure that sank the raw
    models and the template floor guarantees the rest. **But the ladder then
    costs 14.4–16.8 s** — six model calls (three strategies × first + repair)
    before reaching a template that was always going to win — which fails the
    10 s budget that the raw models had passed comfortably. **Reversed, it
    passes:** start from the template, spend exactly one model call trying to
    beat it, keep the template unless the model both validates and scores at
    least as well. Worst case **3,340 ms (0.5B) and 1,876 ms (1B)**, identical
    quality, 5–13× faster. So `model-adapter` should specify **template-first
    with a single model attempt**, not a descending ladder — and item 54's
    "template is the product, model is the polish" is no longer an opinion but
    the only arrangement measured that meets both bars.

58. **Feature extraction measured (closes item 46), and it makes the Pi
    question worse.** Extraction with behaviour 4's bounded rarity counters costs
    **0.07–0.50 µs p99** — cheap, so item 46 overstated the magnitude. But the
    total is **14.98 µs p99**, so the margin against 50 µs is **3.34×**, not the
    4.3× measured on scoring alone. A Cortex-A72 is commonly 4–6× slower than
    this core, which puts the margin **below the bottom of that range**: at 200
    trees a Pi 4 would **more likely than not miss** the budget. That makes item
    43's tree-count recommendation load-bearing rather than tidy.
59. **Say which LRU, and pre-size the maps.** Behaviour 4 says "bounded to 50k
    processes (LRU)" without saying how eviction is chosen. The obvious reading —
    scan for the true least-recently-used — is **O(cap) per event** at capacity
    and is unshippable; **sampled eviction** (consider a handful, drop the oldest
    of those) is O(1) and is what Redis does. Separately, the at-capacity case
    has a **max of 53.9 µs for a single event**, over the whole budget on its own,
    from hash-map growth — so either the budget is a percentile and must say
    which, or the implementation pre-sizes its maps and keeps growth off the hot
    path. *A number without a method, again — the fourth instance after S2, S6
    and item 43.*

**From S7 §2.5 — `03-agent/09-traffic-and-privacy/tls-interception` and D-028**

60. **Chromium needs an enterprise-policy trust path, and the spec must own every
    part of it.** Measured: with the CA installed, listed and at `C,,` trust in
    `~/.pki/nssdb`, **Chromium 154 refuses the minted leaf** for the test origin
    with `net_error -202` (`ERR_CERT_AUTHORITY_INVALID`) and 0 inspected
    requests, while the **same browser through the same proxy with
    `--ignore-certificate-errors` is inspected cleanly**. That control is what
    makes it a finding: a rejected handshake and a request that never arrived
    produce the same zero. `-202` also rules out pinning (`-150`) and over-long
    validity (`-213`), and both certificates are well formed for Chrome's rules
    (SAN present, 30-day leaf, `CA:FALSE` + `serverAuth`, critical `CA:TRUE` +
    `keyCertSign`) — so **the install succeeding is not the browser trusting it**,
    and only a browser completing a handshake proves a trust store works. The
    supported path for an administratively added root is the policy
    `CACertificates` (Chrome 131+) in a managed-policy file. Four things the spec
    must then state, each a decision rather than an implementation detail:
    **where** it goes (`/etc/opt/chrome/policies/managed/` and the per-vendor
    equivalents — **root-owned and system-wide**, which is not the act D-028's
    consent currently describes); **which** forks are supported, since Chrome,
    Chromium, Edge, Brave, Vivaldi and Opera each read their own directory and
    silently covering one is worse than covering none; **what the Console says
    when a user declines** a system-wide browser policy, which is the same
    honesty requirement item 49 puts on QUIC; and **how it is removed**, a CA in
    a managed-policy file being worse to leave behind than one in a user profile
    because it is system-wide and survives profile resets.

    **Measured on 2026-10-05, and it works** (S7 check 13): with the CA in a
    `CACertificates` managed policy and **deleted from the NSS db**, Chromium
    completed the handshake and the proxy inspected the request; with the policy
    file removed, it refused again. That control is what attributes the trust to
    the policy rather than to the system store. So this is a **specification
    gap, not a feasibility problem** — the mechanism exists and is the one the
    spec must name. Still unmeasured: Edge, Brave, Vivaldi and Opera; *which* of
    the three candidate directories this build read (all three were written at
    once); and whether **removing** the policy revokes trust for an
    already-running browser rather than only a fresh profile — which is what
    item 51's off switch actually needs.

**From S6 §6 — `03-agent/03-event-pipeline/SECTION.md` and `storage-api.md`**

61. **A storage throughput budget must name the disk class, the destination
    cardinality, and how many runs the figure is a median of.** S6 §6 bounded the
    indexed `dip`/`pid` columns to realistic cardinality and found **no effect on
    tmpfs** (9.09 → 9.06 core-%/1k, inside a 0.3-point noise floor) — but on the
    5400 rpm HDD **the same configuration measured 1,502 and 619 ev/s**, a 2.4×
    spread, with the two fast runs landing at different pool sizes. So the disk,
    not the keys, dominates the variance, and a single 20-second run cannot
    distinguish a 2.4× effect from nothing. **Consequences:** the published
    "5,000 → 613 ev/s with 16.5% shed" supports only "it sheds heavily"; §4.6's
    cardinality caveat is **unanswered rather than disproved**; and the index-set
    finding that *does* survive is the 3–8× gap between indexed and unindexed
    (4,754–4,768 against 584–1,514 ev/s), which is what item 19 should cite.
    *A number without a method for the fifth time after S2, S6 §4.1 and S9
    twice — and the first one found in a figure a spike of ours had published.*

**From S6 §7 — `03-agent/01-runtime/encrypted-storage` behaviors 6 and 7, and D-074**

62. **Behavior 6 must say how space is *returned*, not only which rows go.** As
    written — "deletes oldest-first above `storage.events_max_gb`" — it is
    unimplementable as a size cap. Measured on 200,000 events (251 MB, cipher on,
    all ten indexes), deleting the oldest half returned **0% of the disk**:
    SQLite puts freed pages on an internal freelist and the filesystem gets
    nothing back. `auto_vacuum` is **NONE** by default, which is what every other
    S6 figure was measured with, so the store as specced never shrinks. Two
    routes work and they are not equivalent: **`VACUUM`** reclaimed 50.9% in
    1,578 ms but rewrites the whole file, blocks, and needs room for a **second
    copy** — at the 5 GB cap that is another 5 GB, which is impossible in exactly
    the near-full state behavior 7 exists for; **`incremental_vacuum`** reclaimed
    48.5% in 1,421 ms **page by page** (29,723 steps), so it runs in bounded
    batches, in place, with no second copy. The spec should require
    `auto_vacuum=INCREMENTAL` **at creation** plus a retention job that drives
    `incremental_vacuum` to completion in batches. Setting it at creation is
    free; setting it later is latched and takes effect only at the next full
    `VACUUM` (verified), so a shipped store is recoverable but only by paying
    that rewrite.

    **Two further things this forces.** *(a)* **D-074 gains a second question**:
    besides what "30 days or 5 GB" promises when 5 GB buys 5.5 hours, it must say
    whether the cap means the live file or the live file **plus freelist** —
    which differ by a factor of two above. *(b)* **Behaviors 6 and 7 interact and
    neither spec says so**: the free-space guard stops writes below 2% free while
    `VACUUM` needs a second copy, so enforcing the cap and surviving a full disk
    pull in opposite directions and the order matters.

    *Worth specifying because the failure is silent:* `PRAGMA incremental_vacuum`
    frees **one page per step**, so a retention job written the obvious way logs
    success, frees a single page, and lets the store grow past its cap forever.
    It reproduces on plain SQLite 3.45.3 without the cipher, so it is the API and
    not SQLCipher.

### 3.2 The gap common to all twelve: arm64, and now the disk

The §1 rules name a Raspberry Pi 4 on aarch64 as real target hardware. **No
spike has run on it**, because there is none on this machine: S1 has the
arm64 binary and a run script ready, S2's `< 4%` Pi budget is unmeasured,
S3, S10, S6, S5, S4, S12, S11, S9, S7 and S8 are x86_64 only, and S5's "30 fps floor on a Pi-class
display" is unmeasured for the same reason. D-015 promises aarch64.

S6 added a second hardware caveat of the same kind: the reference laptop's
disk is a **5400 rpm HDD**, not an SSD, so every I/O figure in S6 is a floor.
S6 brackets each one with a RAM-backed run so an SSD can be placed between
the two, and the CPU verdict on the index set holds either way (69.3% → 64.5%).
The §1 rules also name a 1–2 vCPU VPS, which no spike has used.

**S9 is where this gap stops being a caveat and becomes the answer.** Its one
at-risk budget — scoring at **3.34×** margin once feature extraction is included
(item 58; 4.3× for tree traversal alone) — **sits below** the 4–6× slowdown a
Cortex-A72 is commonly measured at, so on the measured figure a Pi would more
likely than not **miss** the budget. "Can it run on a Pi" is genuinely
unanswered rather than merely unconfirmed. One cross-compiled binary and a few
minutes on real hardware settles it, and `spikes/S1/build.sh` already has the
aarch64 recipe.

S5 adds a third caveat of the same shape, and it is the one most worth closing:
it measured the right **engine** (WebKitGTK 2.52.6) but not the right **host**,
because Tauri's `-dev` headers are not installed on this machine. Its frame
numbers should transfer; **its memory number should not**, and memory is the one
budget it misses. Installing `libwebkit2gtk-4.1-dev` and re-running is a
half-hour job and would settle it.

This needs one of two things, and it is an owner call (**NEEDS EK**): supply
a Pi 4, or drop aarch64 from D-015 for v1 and record it as a return-queue
item. It is not something another spike can resolve.

Arch is the same shape of problem one step smaller: D-015 claims it, no
spike tests it, and the `PKGBUILD` is unwritten.

## 4. Who builds spikes

Ek or a build agent. Spikes are good work for a coding agent: give it the
row above, the relevant spec, and the fixture. The Ops Agent's T1 task
(`90-operations/OPS-AGENT.md`) can run spikes, but it only opens a branch
and a write-up. It never merges.
