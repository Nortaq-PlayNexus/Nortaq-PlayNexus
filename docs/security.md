# Security notes

## Credential handling

1. **No committed credentials.** GitHub Actions uses the built-in
   `secrets.GITHUB_TOKEN` where required. It is supplied at runtime and must never
   be printed or written to repository files. This statement does not claim that
   ephemeral Actions tokens or connected-MCP credentials do not exist.
2. **Least privilege.** The Rebroadcast job receives `contents: write` because it
   commits generated profile assets. The Pages deployment job receives
   `contents: read`, `pages: write`, and `id-token: write`. Other jobs inherit
   the workflow's read-only `contents` permission.
3. **No output leakage.** Scripts may read `GH_TOKEN` or `GITHUB_TOKEN` from the
   environment but must never log credential values. Workflows must not echo
   `${{ secrets.* }}`.
4. **Public facts only.** Rebroadcast fetches public profile/repository data.
   Generated contributions must not include private repository contents.
5. **SIGNAL HASH.** Its salt is fixed and public. It is a freshness/integrity
   marker, not a secret or password hash.
6. **Future credentials.** Any additional credential must be stored in GitHub
   Actions Secrets or an appropriate external secret manager, scoped to the
   minimum required permissions and documented without disclosing its value.

## Secret scanning status

Automated full-history secret scanning and GitHub push protection have **not
been verified as enabled** by this repository audit. Do not interpret the
absence of a finding in a limited scan as proof that repository history is
clean. Enable and verify GitHub secret scanning/push protection where available,
and run a full-history Gitleaks scan before treating this repository as cleared.
Any confirmed credential must be revoked by its owner and investigated; do not
rewrite history automatically.

## Workflow maintenance

- Keep workflow permissions job-scoped and minimal.
- Pin third-party Actions to verified full commit SHAs before treating the
  workflow supply chain as fully hardened. Current action references still use
  version tags; SHA pinning remains an open hardening item.
- Review workflow changes alongside this document so the description stays
  aligned with the actual YAML.
