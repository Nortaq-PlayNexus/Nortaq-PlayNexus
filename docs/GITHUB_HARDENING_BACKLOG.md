# GitHub Hardening Backlog

**Status:** remediation branch in progress. This is an evidence-led backlog, not a
claim that every repository or security setting has been audited.

## Changes prepared in this branch

- [x] Scope Rebroadcast permissions to the jobs that need them.
- [x] Remove silent success after failed Git push/rebase attempts.
- [x] Make Zenodo API failure and empty-result conditions return non-zero while
      preserving the last-known-good README section.
- [x] Add regression tests for Zenodo sync failure, empty results, missing
      markers, and successful replacement.
- [x] Correct security documentation to match job-level permissions and disclose
      the unverified status of full-history secret scanning.
- [x] Replace the manually hard-coded repository-count badge with a dynamic
      GitHub repositories badge.
- [x] Remove the unsupported "military-grade" description from the profile.

## Still required before declaring the portfolio hardened

| ID | Status | Required work | Why it is not marked complete |
|---|---|---|---|
| GH-01 | BLOCKED | Pin every third-party GitHub Action to a verified full commit SHA. | The correct upstream SHAs and release provenance must be independently verified; no SHA is guessed. |
| GH-02 | BLOCKED | Run Gitleaks across every accessible repository's complete Git history. | The connected repository API does not provide a trustworthy full-history clone/scan. |
| GH-03 | BLOCKED | Verify GitHub secret scanning and push protection settings for each repository. | Repository security settings were not exposed by the available read/write operations. |
| GH-04 | NOT TESTED | Verify the new repository-count badge endpoint and rendered README. | Rendering and live Shields endpoint response have not been checked. |
| GH-05 | NOT TESTED | Run all workflow and Python regression tests on GitHub Actions. | Branch changes must pass their actual CI runs before merge. |
| GH-06 | BLOCKED | Audit all repositories, not only the priority repositories. | The first pass was targeted and must not be represented as an exhaustive organization-wide audit. |

## Merge policy

- Do not merge a branch while its required CI is failing.
- Do not treat a missing scan result as a clean scan.
- Do not publish secrets, local-only evidence, or sensitive investigation
  material to resolve a CI failure.
- Do not rewrite Git history automatically.
- Close each backlog item only with a reproducible result and a source reference.
