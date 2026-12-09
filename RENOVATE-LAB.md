# Renovate experiment

This fork of [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) is
used to try [Renovate](https://docs.renovatebot.com/) on a real application.
It is not a maintained copy of Juice Shop: use the upstream project.

- Branch `renovate-lab` (default) starts from the `v20.5.0` release, unchanged
  apart from this file, `renovate.json5` and the CI workflow.
- Juice Shop is **deliberately vulnerable**, and many of its outdated
  dependencies are outdated on purpose: they power its hacking challenges.
  Updates proposed here may break challenges; the tests are what decide.
- `.github/workflows/renovate-lab-ci.yml` replaces upstream's workflows with
  the checks an update has to pass: lint, server, API and frontend tests.

Security scans run in this repository's own CI, with the appsec lab's
reusable workflow ([vtr4n/appsec-lab-2026](https://github.com/vtr4n/appsec-lab-2026),
`appsec-scan.yml`, pinned to a lab commit), in report-only mode for now:

- on pull requests, a source scan next to the tests (`renovate-lab-ci.yml`);
- on each push to `renovate-lab`, the source and the image just published
  (`image.yml`): the reports the lab imports into DefectDojo.

The gate's exceptions live here, in `.security-baseline.json`, and the
assessments of the image's packages in `vex/openvex.json`.

Stages, each a change to `renovate.json5`:

1. Inventory: everything waits for approval on the Dependency Dashboard (done).
2. Security updates (osv.dev) open pull requests directly, at the lowest fixed version (current).
3. Routine flow: groups, schedule, lockfile maintenance.
4. Automerge of patch and minor updates when CI passes.
