# Deploying GoRefer from GitHub Actions (cloud deploy)

Owner-approved 2026-12-09: production may be deployed from any Claude session or from github.com,
not only from the owner's PC. It runs the same `scripts/deploy.sh` / `scripts/rollback.sh`.

## Trigger

```bash
gh workflow run deploy.yml --ref main -f action=deploy -f sha=<commit on main>   # default sha = main HEAD
gh workflow run deploy.yml --ref main -f action=rollback                         # previous release
gh run watch                                                                      # follow it
```

Inputs: `outside_window=true` (owner-approved exception to 21:00-23:30 IST), `allow_upgrade=true`
(= `DEPLOY_ALLOW_UPGRADE=1`).

## Rules the workflow enforces

- Only from `main`; the commit must already be on `main`; no failed check run on it.
- 21:00-23:30 IST window unless `outside_window=true` (one deploy per day is still the rule; ask the owner for exceptions).
- One run at a time. `deploy.sh` keeps its hash-verify, pre-flip health probe and auto-rollback.
- Afterwards the run reads `DEPLOYED_SHA` back from the box, requires it to equal the requested commit,
  probes `/api/health`, and prints the rollback target in the run summary.
- Whoever triggers it still needs the owner's go-ahead for that deploy. Log a STATUS entry in `gorefer-ops`.

## One-time setup (repo secrets, Settings > Secrets and variables > Actions)

| Secret | Value |
|---|---|
| `DEPLOY_SSH_KEY` | private half of a NEW key pair made only for this (`ssh-keygen -t ed25519 -N "" -f gh_deploy`); public half appended to `/root/.ssh/authorized_keys` on the box |
| `DEPLOY_SSH_HOSTNAME` | the production host (value in `gorefer-ops/docs/deploy/DEPLOY-TARGET.md`) |
| `DEPLOY_KNOWN_HOSTS` | output of `ssh-keyscan -t ed25519 <host>`, checked against the box's own `/etc/ssh/ssh_host_ed25519_key.pub` |

Also create the GitHub Environment `production` (Settings > Environments), limited to the `main` branch.
Revoke the access by deleting the line from `authorized_keys`.
