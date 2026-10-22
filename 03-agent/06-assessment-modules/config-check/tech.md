# Tech Spec: Config Check (security configuration assessment)

**Product spec:** [product.md](product.md)
**Mode:** greenfield
**Code researched at:** n/a (greenfield)

## Context
Module `config_check`; evaluator is pure and runs against a configurable root path for fixture testing.

## Target layout
- `crates/modules/config_check/src/policy.rs` — parser + validator
- `crates/modules/config_check/src/eval/` — one file per condition type
- `crates/modules/config_check/src/allowlist.rs` — read-only command allowlist
- `policies/builtin/symbiot-linux-baseline.yml` — policy (our text)
- `crates/modules/config_check/rules/config.yml` — finding → alert rules

## Proposed changes
### 1. Format + parser
—

### 2. Evaluators
Root-path aware for fixtures.

### 3. Scheduler + triggers
Subscribes to file events for read paths.

### 4. Baseline policy
Each check with fixture pass/fail tests.

## Data and contracts
Types come from `crates/symbiot-contracts`; this spec adds no new shared types.

## Testing
Tests run without root against `crates/symbiot-testkit` fakes unless marked `integration-root` (runs in the CI VM with a real kernel).

| Behavior # | Test name | Type |
|---|---|---|
| 1 | `policy_format_parsed` | unit |
| 2 | `baseline_policy_content` | unit |
| 3 | `applies_to_filter` | unit |
| 4 | `finding_per_check` | unit |
| 5 | `scheduled_and_triggered` | unit |
| 6 | `score_and_trend` | unit |
| 7 | `safe_command_checks` | unit |

## Rollout / migration
None — new code, no existing data or users.

## Current symbiot-gpt implementation (partial)

The additive `agent/symbiotd/src/config_check.rs` preview accepts bounded file, sysctl, service, package, command, directory-integrity, SSH, sudo, and mount-option conditions with all/any/not. Service state reads fixed `systemctl is-active` or `is-enabled` arguments; package state reads `dpkg-query -W` with a fixed status format; command output supports only `uname -r` and `systemctl is-system-running`. These probes use no shell, have a three-second deadline and a 64 KiB output cap. Fixture-root previews do not query the host for these conditions; injected fixture probes test pass/fail/unknown and ensure raw command output is not returned. Invalid or unavailable probe state remains `unknown`.

Optional `applies_to` rules now validate bounded distribution IDs and version prefixes. The evaluator reads only `ID` and `VERSION_ID` from a bounded, no-follow `/etc/os-release` or `/usr/lib/os-release` file under its root. A distro or version mismatch skips all checks with `not_applicable` and no score; a missing or invalid identity/version is `unknown`. Fixture tests cover these outcomes and symlink fallback without reading outside the fixture root. This follows the [os-release format](https://www.freedesktop.org/software/systemd/man/latest/os-release.html).

The built-in preview now contains 47 bounded SSH base, /tmp, kernel, network, account-file, sudoers-metadata, and NOPASSWD-tag checks. A `sysctl_minimum` evaluator accepts stronger integer settings, so ptrace scope 2 or 3 does not fail a requirement of at least 1. The added network, OpenSSH base-setting, sticky-directory, file-owner, sudoers-mode, and NOPASSWD-tag checks have pass/fail/unknown fixtures. File ownership uses the same component-wise no-follow metadata read as file mode; missing or symlinked paths stay unknown. Built-in sensitive-file metadata checks require regular files, while the /tmp sticky-bit check requires a directory, so a substituted file type cannot pass. OpenSSH base settings use a fixed, no-shell `/usr/sbin/sshd -T` probe with a three-second deadline and 64 KiB output cap. The evaluator requires exactly one effective value for each of `PermitRootLogin`, `PasswordAuthentication`, and `KbdInteractiveAuthentication`; unavailable, malformed, or duplicate output stays unknown, and raw output is never returned. `Match` rules need connection-specific `-C` parameters, so this base-context preview cannot establish machine-wide SSH hardening. This follows the [OpenSSH sshd manual](https://man.openbsd.org/sshd.8). The NOPASSWD scan reads `/etc/sudoers` and simple `@include`, `@includedir`, `#include`, and `#includedir` paths with component-wise no-follow opens. It caps each file at 64 KiB, the traversal at 64 files and 1 MiB, each include directory at 128 entries, and nesting at eight. Missing, symlinked, oversized, or unsupported include sources yield unknown unless an inspected active NOPASSWD tag already yields failed; comments and quoted values are ignored, and raw policy text is not returned. It does not validate the full sudoers grammar or prove effective privileges; see the [sudoers manual](https://man7.org/linux/man-pages/man5/sudoers.5.html). It remains a preview with `counts_as_pass: false`. Although the preview now has 47 checks, the required SSH Match-context, firewall, update, full sudo policy interpretation, other PATH entries, and other mount contexts remain absent. Distro applicability is implemented; daily/change-triggered scheduling, findings/alerts, and persisted full score/trend remain pending. A local-human-started `config_check.runs.start` now saves a fresh 47-check partial preview atomically in the Agent encrypted store, with policy digest, observation time, a 30-run limit, and a 2 MiB history cap; `config_check.runs.list` reads the history. These snapshots stay `counts_as_pass: false`, and `assessment.status` includes the latest one while Config Check remains unknown. A socket fixture verifies actor and plan denial, saved result and audit, status, and a lost reply; a store fixture verifies restart and retention. Modules shows the retained history and uncertain-write guidance. The preview cannot satisfy the full Config Check behavior or assessment score.

Four fixed system command directories (`/usr/bin`, `/usr/sbin`, `/usr/local/bin`, `/usr/local/sbin`) now use a `path_directory_integrity` condition. The Agent verifies directory ownership and group/world write bits, then inspects at most 8,192 direct entries through the verified directory descriptor. A wrong owner or writable directory/entry fails; missing paths, symlinks, unusual entries, read failures, and the entry limit produce unknown unless a failure was already found. This is a bounded subset of PATH safety, not a claim about each user or service PATH. Fixture and real socket tests cover safe/unsafe/unknown results and preserve the non-passing preview.

The `mount_options` condition reads at most 256 KiB and 4,096 lines from `/proc/<Agent PID>/mountinfo` with no-follow component opens. It matches only an exact mountpoint and checks per-mount options. The built-in preview checks `nodev,nosuid,noexec` for `/dev/shm` and `noexec` for a dedicated `/tmp` mount; a missing exact mount is unknown, not a failure or pass. Duplicate, malformed, unreadable, and capped data are also unknown. Fixture and socket tests preserve the partial, non-passing result. The parser follows the [Linux mountinfo format](https://www.kernel.org/doc/html/v6.14/filesystems/proc.html#proc-pid-mountinfo-information-about-mounts).

The kernel and filesystem meanings used for these checks follow the [Linux IP sysctl documentation](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html), [Yama ptrace documentation](https://www.kernel.org/doc/html/latest/admin-guide/LSM/Yama.html), and [filesystem sysctl documentation](https://www.kernel.org/doc/html/latest/admin-guide/sysctl/fs.html).
