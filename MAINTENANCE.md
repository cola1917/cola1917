# Profile Maintenance

This is the source for `cola1917/cola1917`. The repository must be public and contain a non-empty root `README.md` on the default branch to appear on the GitHub profile. See [GitHub's profile README documentation](https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme).

## Profile README

`README.md` and `README.zh-CN.md` are hand-written bilingual name cards: identity, interests, job-seeking status, a contact `mailto:` link, a short PR-evidence line, and a skills badge row. They are never rewritten by the sync script.

The skills badges are static `img.shields.io/badge/...` images. They carry no scripts, fonts, or tracking parameters; `scripts/validate_profile.py` forbids any other image source and any unsafe HTML in the READMEs. The detailed contribution ledger remains in `CONTRIBUTIONS.md`, and project writing remains on [Engineering Notes](https://cola1917.github.io/).

## Update the ledger locally

Requirements: Python 3.10+ and an authenticated GitHub CLI (`gh`). Both scripts use only Python's standard library. Existing CLI credentials are used internally; neither script extracts or stores a token.

```sh
python scripts/update_contributions.py --username cola1917
python scripts/update_contributions.py --offline --check
python -m unittest discover -s tests -v
python scripts/validate_profile.py
git diff --check
git diff
```

Without `--username`, the script uses the current authenticated account. Explicit usernames must match `data/editorial.json`, preventing accidental replacement of this profile with another author's ledger.

`--check` makes no writes and exits nonzero if generated output differs. `--offline` renders the saved snapshot without claiming to reverify it remotely. Live runs always recheck the PR detail endpoint; no stale cached merge status is treated as fresh evidence.

`scripts/update_contributions.py` replaces only the `<!-- BEGIN AUTO:MERGED_PRS -->` region of `CONTRIBUTIONS.md` and writes `data/merged_prs.json`. README bytes outside generated regions are never touched; there are no generated regions in the READMEs.

## Evidence and editorial boundaries

- `data/merged_prs.json` contains all successfully verified **public** PRs authored by this account, not only the four featured upstream repositories. It records merge timestamps/commits, repository ownership/fork status, file metadata, patch hashes when available, and discussion URLs. Raw private content, raw comment bodies, and binary assets are not exported.
- Search is paginated and recursively divided into disjoint creation-time windows if it exceeds GitHub's 1,000-result cap. Incomplete or inconsistent search results fail closed. GitHub search indexing can lag; completeness means all matches returned by the authenticated search at collection time.
- Every record requires matching PR author, a non-null merge time, `merged=true`, the expected public base repository, and a complete changed-file list. Bot-authored search matches are excluded. Personal repositories and fork merges remain separate from upstream acceptance. Only the four explicitly allowlisted canonical repositories receive the `verified_upstream` category; other public collaboration is not automatically called upstream.
- `data/editorial.json` is the manually reviewed technical layer. Each summary is bound to a reviewed PR head SHA. New PRs get a factual file/change-count summary marked `pending_editorial_review`. Review their diff and discussion before adding a technical summary. If a head changes, its old summary is not reused.
- The README's upstream PR count and the ledger's entries describe linked public evidence only; the upstream simulation suites have not been rerun by this profile's sync or validation scripts.

On collection/API failure, the previous complete README, ledger, and data remain intact. Successfully verified public records are saved in ignored `.local/sync_partial.json`, clearly marked incomplete. No unverified PR is promoted to the profile. Reauthenticate or wait for the API quota to recover, then rerun.

## Publishing and automation

Review changes locally before pushing. This tooling never creates a repository, pushes a branch, posts a message, or opens a PR. No GitHub Actions workflow is enabled: the reliable local sync is sufficient for now.

A future Actions job must supply its own GitHub-provided `GH_TOKEN` environment variable; it cannot access this machine's keyring login. Use a read-only collection job (`contents: read`), fixed author `cola1917`, and reviewed artifacts. Any write/PR job should have only the additional permissions it needs. Do not add a personal token to source control.
