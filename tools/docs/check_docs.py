#!/usr/bin/env python3
"""Repo checks for the Symbiot documentation set.

Run from anywhere:  python3 tools/docs/check_docs.py
Exit code 0 = clean, 1 = problems found. No network, no dependencies.

Checks:
  1. dangling doc paths (a path written in any .md that does not exist)
  2. every spec has as many named tests as behaviors (DoR)
  3. no spec has more than 10 behaviors (DoR)
  4. every D-xxx mentioned anywhere exists in decisions-log.md
  5. every SECTION.md spec list matches its folders
  6. every fixture scenario named in a SECTION.md exists in fixtures.md
  7. every behavior of every spec is placed exactly once: in one increment
     (20-increments/*/INCREMENT.md) or one return-queue group (RETURN-QUEUE.md)
  8. every prompt in prompts/ starts with Serves / Inputs / Outputs / Gate
  9. the spike results layer agrees with itself: every spike graded in
     FEASIBILITY-SPIKES.md §3 has a write-up copy and a logs/<spike>/ directory
     with a PROVENANCE.txt, and the commit named in §3, in the copy's header and
     in PROVENANCE.txt is the SAME commit (these drifted twice: S7's verdict and
     S5's pointer)
 10. §3.1's numbered spec changes are contiguous with no duplicates, and every
     "item N" reference in the file resolves to one that exists
 11. the pass/partial tally written in prose matches the §3 table it describes,
     in FEASIBILITY-SPIKES.md and in README.md
It also reports (not a failure) how many NEEDS EK markers are open.
Used by the Ops Agent tasks T2 and T3 (90-operations/OPS-AGENT.md).
"""
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
GROUPS = ("00-foundation", "01-frontend", "02-backend", "03-agent", "10-discovery", "15-design",
          "20-increments", "80-go-to-market", "90-operations", "99-integration", "prompts")
SPEC_GROUPS = ("01-frontend", "02-backend", "03-agent", "99-integration")
SKIP_DIRS = ("archive", ".git", "node_modules")


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def md_files():
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            if f.endswith(".md"):
                yield os.path.relpath(os.path.join(root, f), ROOT)


problems = []
PLANNED = set()
_pp = os.path.join(ROOT, "tools", "docs", "planned-paths.txt")
if os.path.exists(_pp):
    PLANNED = {l.strip() for l in open(_pp, encoding="utf-8") if l.strip() and not l.startswith("#")}
path_re = re.compile(r"(?<![\w/.-])((?:%s)(?:/[A-Za-z0-9_.*-]+)*)" % "|".join(GROUPS))

# 1. dangling paths
for rel in md_files():
    if "templates/" in rel:
        continue
    for m in path_re.finditer(read(rel)):
        ref = m.group(1).rstrip(".,")
        if "*" in ref or ref in PLANNED or any(ref.startswith(x + "/") for x in PLANNED):
            continue
        parts = ref.split("/")
        if len(parts) >= 2 and re.fullmatch(r"\d\d", parts[1]):  # short alias like 03-agent/02
            group = os.path.join(ROOT, parts[0])
            if not any(x.startswith(parts[1] + "-") for x in os.listdir(group)):
                problems.append(f"dangling alias {ref} in {rel}")
            continue
        if not (os.path.exists(os.path.join(ROOT, ref)) or os.path.exists(os.path.join(ROOT, ref + ".md"))):
            problems.append(f"dangling path {ref} in {rel}")

# 2-3. behaviors vs tests
spec_count = 0
for g in SPEC_GROUPS:
    for root, _, files in os.walk(os.path.join(ROOT, g)):
        if "product.md" not in files:
            continue
        rel = os.path.relpath(root, ROOT)
        spec_count += 1
        p, t = read(rel + "/product.md"), read(rel + "/tech.md")
        beh = p.split("## Behavior\n")[1].split("\n## ")[0] if "## Behavior\n" in p else ""
        b = len(re.findall(r"^\d+\. ", beh, re.M))
        tests = t.split("## Testing")[1] if "## Testing" in t else ""
        n = len(re.findall(r"^\| \d+ \| `", tests, re.M))
        if b != n:
            problems.append(f"{rel}: {b} behaviors but {n} named tests")
        if b > 10 and ("New in the rebuild" in p or "New in wave" in p):
            problems.append(f"{rel}: {b} behaviors (limit 10)")

# 4. decision ids
known = set(re.findall(r"### (D-\d+)", read("00-foundation/decisions-log.md")))
reserved = {f"D-0{n}" for n in range(53, 57)}  # Part B, written in Wave 2
for rel in md_files():
    if "archive" in rel:
        continue
    for d in set(re.findall(r"\bD-\d{3}\b", read(rel))):
        if d not in known and d not in reserved:
            problems.append(f"unknown decision {d} in {rel}")

# 5. SECTION lists
for g in ("01-frontend", "02-backend", "03-agent"):
    for s in sorted(os.listdir(os.path.join(ROOT, g))):
        d = os.path.join(ROOT, g, s)
        if not os.path.isdir(d) or not os.path.exists(os.path.join(d, "SECTION.md")):
            continue
        listed = re.findall(r"^\d+\. `([a-z0-9-]+)/`", read(f"{g}/{s}/SECTION.md"), re.M)
        folders = sorted(x for x in os.listdir(d) if os.path.isdir(os.path.join(d, x)))
        if sorted(listed) != folders:
            problems.append(f"{g}/{s}/SECTION.md list differs from folders: {set(listed) ^ set(folders)}")

# 6. fixture scenarios
scen = set(re.findall(r"^\| `([a-z_]+)` \|", read("00-foundation/mocks/fixtures.md"), re.M))
for rel in md_files():
    if rel.endswith("SECTION.md"):
        m = re.search(r"scenarios?:? (.*)", read(rel))
        if m:
            for x in re.findall(r"`([a-z_]+)`", m.group(1)):
                if x not in scen:
                    problems.append(f"scenario {x} named in {rel} is not in fixtures.md")

# 7. increments + return queue place every behavior exactly once
def behavior_count(spec):
    p = read(spec + "/product.md")
    beh = p.split("## Behavior\n")[1].split("\n## ")[0] if "## Behavior\n" in p else ""
    return len(re.findall(r"^\d+\. ", beh, re.M))

def parse_behaviors(cell, n):
    cell = cell.strip()
    if cell == "all":
        return list(range(1, n + 1))
    out = []
    for part in cell.split(","):
        part = part.strip().replace("–", "-")
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out

row_re = re.compile(r"^\| `((?:01-frontend|02-backend|03-agent|99-integration)/[a-z0-9/-]+)` \| ([^|]+) \|", re.M)
inc_dir = os.path.join(ROOT, "20-increments")
placed = {}
if os.path.isdir(inc_dir):
    sources = [os.path.join("20-increments", d, "INCREMENT.md") for d in sorted(os.listdir(inc_dir))
               if os.path.exists(os.path.join(inc_dir, d, "INCREMENT.md"))]
    if os.path.exists(os.path.join(inc_dir, "RETURN-QUEUE.md")):
        sources.append("20-increments/RETURN-QUEUE.md")
    for src in sources:
        text = read(src)
        if src.endswith("RETURN-QUEUE.md"):  # group sections: "## <rank>. <name>"
            chunks = re.split(r"^## (\d+)\. ", text, flags=re.M)
            parts = [(f"{src}#group-{chunks[i]}", chunks[i + 1]) for i in range(1, len(chunks), 2)]
        else:
            parts = [(src, text)]
        for where, body in parts:
            for spec, cell in row_re.findall(body):
                if not os.path.exists(os.path.join(ROOT, spec, "product.md")):
                    problems.append(f"{where}: {spec} is not a spec")
                    continue
                n = behavior_count(spec)
                try:
                    nums = parse_behaviors(cell, n)
                except ValueError:
                    problems.append(f"{where}: cannot read behaviors '{cell.strip()}' for {spec}")
                    continue
                for i in nums:
                    if i < 1 or i > n:
                        problems.append(f"{where}: {spec} has no behavior {i} (it has {n})")
                    placed.setdefault(spec, {}).setdefault(i, []).append(where)
    for g in SPEC_GROUPS:
        for root, _, files in os.walk(os.path.join(ROOT, g)):
            if "product.md" not in files:
                continue
            spec = os.path.relpath(root, ROOT)
            n = behavior_count(spec)
            for i in range(1, n + 1):
                w = placed.get(spec, {}).get(i, [])
                if len(w) == 0:
                    problems.append(f"{spec} behavior {i} is in no increment or queue group")
                elif len(w) > 1:
                    problems.append(f"{spec} behavior {i} is placed twice: {w}")

# 8. prompt headers
pdir = os.path.join(ROOT, "prompts")
if os.path.isdir(pdir):
    for root, _, files in os.walk(pdir):
        for f in files:
            if f.endswith(".md") and f != "README.md":
                rel = os.path.relpath(os.path.join(root, f), ROOT)
                head = read(rel)[:1500]
                for label in ("**Serves:**", "**Inputs:**", "**Outputs:**", "**Gate:**"):
                    if label not in head:
                        problems.append(f"{rel}: missing {label} in its header")

# ---------------------------------------------------------------- 9, 10, 11
# The results layer. These exist because every defect found in it so far was a
# statement that had stopped matching the table or the file beside it, which no
# other check looks at: a verdict left at "pass" in three files after a later
# arm failed, and a commit pointer left behind when a spike gained a commit.
FEAS = "10-discovery/FEASIBILITY-SPIKES.md"
feas = read(FEAS)
if feas:
    # 9. one commit per spike, named identically in all three places
    pointers = dict(
        (m.group(2), (m.group(1), m.group(3)))
        for m in re.finditer(
            r'results/spikes/(S(\d+)-[a-z0-9-]+\.md)` — code at `spikes/S\2` ([0-9a-f]{7,})',
            feas)
    )
    graded = set(re.findall(r'^\| S(\d+) \| [^|]*\| \*\*(?:pass|partial|fail)', feas, re.M))
    for sp in sorted(graded, key=int):
        if sp not in pointers:
            problems.append(f"{FEAS}: S{sp} is graded in §3 but has no raw-numbers pointer")
            continue
        fname, phash = pointers[sp]
        where = {"§3 pointer": phash}

        rel = "10-discovery/results/spikes/" + fname
        head = read(rel).split("\n", 1)[0]
        if not head:
            problems.append(f"{rel}: write-up copy for S{sp} is missing or empty")
        else:
            m = re.search(r'branch spikes/(S\d+), commit ([0-9a-f]{7,})', head)
            if not m:
                problems.append(f"{rel}: first line does not name the source branch and commit")
            else:
                if m.group(1) != "S" + sp:
                    problems.append(f"{rel}: header names branch {m.group(1)}, expected spikes/S{sp}")
                where["copy header"] = m.group(2)

        prov = f"10-discovery/results/spikes/logs/S{sp}/PROVENANCE.txt"
        if not os.path.exists(os.path.join(ROOT, prov)):
            problems.append(f"{prov}: missing (S{sp}'s raw logs have no provenance)")
        else:
            m = re.search(r'commit ([0-9a-f]{7,})', read(prov))
            if not m:
                problems.append(f"{prov}: names no commit")
            else:
                where["log PROVENANCE"] = m.group(1)

        if len(set(where.values())) > 1:
            detail = ", ".join(f"{k}={v}" for k, v in sorted(where.items()))
            problems.append(f"S{sp}: the source commit differs between places -> {detail}")

    # 10. §3.1 item numbering, and references into it.
    # Scope the numbering scan to §3.1 itself. Scanning the whole file happens to
    # work only while §3.1 holds the file's only numbered list; any ordinary 1-2-3
    # list added elsewhere would merge into it and report invented gaps.
    m31 = re.search(r'^### 3\.1 .*?(?=^### |^## )', feas, re.M | re.S)
    sec31 = m31.group(0) if m31 else ""
    items = [int(m.group(1)) for m in re.finditer(r'^(\d+)\. ', sec31, re.M)]
    if items:
        for i in sorted({i for i in items if items.count(i) > 1}):
            problems.append(f"{FEAS}: §3.1 item {i} is numbered twice")
        for i in range(1, max(items) + 1):
            if i not in items:
                problems.append(f"{FEAS}: §3.1 item numbering skips {i}")
        known_items = set(items)
        # Check the endpoints a reference names, rather than expanding the
        # range: capping the expansion to keep it cheap is exactly how a
        # reference to 'items 15-99' passed while 56-99 did not exist.
        for m in re.finditer(r'items? \*{0,2}(\d+)\*{0,2}(?:\s*[–-]\s*\*{0,2}(\d+)\*{0,2})?', feas):
            named = [int(m.group(1))]
            if m.group(2):
                named.append(int(m.group(2)))
            for i in named:
                if i not in known_items:
                    problems.append(f"{FEAS}: reference to item {i} ('{m.group(0).strip()}') but there is no such item")
            if len(named) == 2 and named[1] < named[0]:
                problems.append(f"{FEAS}: reference '{m.group(0).strip()}' runs backwards")

    # 11. a prose tally has to match the table it describes
    table = re.findall(r'^\| S(\d+) \| [^|]*\| \*\*(pass|partial|fail)', feas, re.M)
    if table:
        n_pass = sum(1 for _, v in table if v == "pass")
        n_part = sum(1 for _, v in table if v == "partial")
        words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
                 "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}
        def num(t):
            t = t.lower().strip("*")
            return words.get(t, int(t) if t.isdigit() else None)
        pass_set = {s_ for s_, v in table if v == "pass"}
        part_set = {s_ for s_, v in table if v == "partial"}
        words = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
                 "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}

        def _num(t):
            t = t.lower().strip("*")
            return words.get(t, int(t) if t.isdigit() else None)

        def _fmt(x):
            return ", ".join("S" + n for n in sorted(x, key=int)) or "none"

        # A tally is written either as counts ("six pass, six are partial") or as
        # the spike ids themselves ("S1, S3 ... pass; S2, S5 ... partial"), and it
        # wraps across lines, so scan SENTENCES of whitespace-normalised text
        # rather than lines. The id form is what README uses, and comparing sets
        # catches a spike listed on the wrong side, not just a wrong total.
        for rel in (FEAS, "README.md"):
            flat = re.sub(r"\s+", " ", read(rel))
            for sent in re.split(r"(?<=[.|])\s", flat):
                lo = sent.lower()
                ip, iq = lo.find(" pass"), lo.find("partial")
                if ip < 0 or iq < 0 or ip >= iq:
                    continue
                said_pass = set(re.findall(r"\bS(\d+)\b", sent[:ip]))
                said_part = set(re.findall(r"\bS(\d+)\b", sent[ip:iq]))
                if said_pass and said_part:
                    if said_pass != pass_set or said_part != part_set:
                        problems.append(
                            f"{rel}: a tally lists {_fmt(said_pass)} as pass and "
                            f"{_fmt(said_part)} as partial, but §3 grades "
                            f"{_fmt(pass_set)} pass and {_fmt(part_set)} partial")
                    continue
                m = re.search(r"\*{0,2}(\w+)\*{0,2} pass(?:es)?[,;] \*{0,2}(\w+)\*{0,2}"
                              r" (?:are |is )?partial", sent)
                if m:
                    a, b = _num(m.group(1)), _num(m.group(2))
                    if a is not None and b is not None and (a, b) != (len(pass_set), len(part_set)):
                        problems.append(
                            f"{rel}: prose says {a} pass / {b} partial but §3 grades "
                            f"{len(pass_set)} pass / {len(part_set)} partial "
                            f"('{m.group(0).strip()}')")

# Ops Agent OUTPUT under 90-operations/reports/ and 90-operations/runs/
# ENUMERATES the markers (task T4), so counting its text inflates the very number
# it reports: the first digest pushed the total 31 -> 35 by quoting it, and its run
# record then pushed it to 40. A report about the markers must not change the
# marker count. Excluding only reports/ and forgetting runs/ was the same mistake
# twice, so this excludes the task's output as a whole.
OPS_OUTPUT = ("90-operations/reports/", "90-operations/runs/")
needs = sum(read(rel).count("NEEDS EK") for rel in md_files()
            if not rel.startswith(OPS_OUTPUT))
placed_n = sum(len(v) for v in placed.values())
print(f"specs: {spec_count} | behaviors placed: {placed_n} | decisions: {len(known)} | open NEEDS EK markers: {needs}")
if problems:
    print(f"{len(problems)} problem(s):")
    for p in sorted(set(problems)):
        print("  -", p)
    sys.exit(1)
print("clean")
