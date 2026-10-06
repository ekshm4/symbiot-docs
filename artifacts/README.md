# artifacts

Sources of the pages published on claude.ai for this project. The published
pages are private to Ek's account. Open the files here in any browser for a
read-only copy.

| Page | Source here | Published | What it is |
|------|-------------|-----------|------------|
| **Symbiot Test Tracker** | `test-tracker/index.html` | https://claude.ai/artifact/4j8EEhoHhkVuzxc6Xr4WtU | All 925 named tests by section and spec, tagged with where each is built (Inc 0, 1, 2 or a return-queue group), with filters and pass/fail status |
| **Symbiot Architecture Diagrams** | `architecture-diagrams/index.html` | https://claude.ai/artifact/EkuzxNW1DmgChUgFSaFLV9 | The five diagrams: Agent data path, control path, lifecycle, App backend, Operator flow |
| **Symbiot Build Progress** | `symbiot` repo: `tools/dev/progress.py` | https://claude.ai/artifact/V3y3ZzZUxfRUiXKcKwgaAF | Every test and acceptance check that actually ran, generated from `cargo test` output and the guest serial logs |

Notes:

- **Build Progress is generated, not edited.** Its source lives in the `symbiot`
  code repo rather than here, because it is produced from that repo's own test
  output: `tools/dev/progress.py` runs the suites, parses `packaging/logs/guest-*.log`,
  and writes the page. Regenerate and republish rather than editing the HTML.
- **It is not the Test Tracker.** The tracker lists all 925 named tests from the
  specs, including specs nothing has been written for yet, and its status is set
  by hand. Build Progress reports only what ran. Nothing maps one onto the other
  yet, and neither page pretends to.

- **Tracker status lives on claude.ai.** The pass/fail you click is saved
  in the published page's own storage, not in this file. Opened locally,
  the page works but doesn't save.
- **Diagram sources:** `00-foundation/diagrams/*.mmd` (Mermaid, which GitHub
  renders). `architecture-diagrams/images/` has the rendered SVG and PNG
  versions, to use in slides or the README.
- **Keep them in sync.** When specs or increments change, regenerate the
  tracker data from the repo, republish the page, and update the file here
  in the same PR.
