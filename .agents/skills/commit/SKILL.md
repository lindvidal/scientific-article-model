---
name: commit
description: Create sequential git commits (v0000 - <summary>) after the
  project's quality gate, then push the current branch to origin right away. Use
  when the user asks to commit or types /commit.
---

# Commit (`/commit`)

## When to Use

- The user invokes `/commit` or asks to commit.
- You need the next `v0000` version number of a repository.

## Requirements

- `git`. The helper uses only the Python standard library.
- `<skill-dir>` is the folder that holds this `SKILL.md`.

Read `.agents/rules/git_workflow.md` first when it exists. It defines the gate and branch conventions and prevails over this skill. Run every command from the repository root. On Windows PowerShell, chain with `;`, not `&&`.

## 1. Inspect

1. Run `git status --short` and `git diff --stat`.
2. Identify the files that belong to this change. Never run `git add -A` when unrelated or untracked files exist; leave those out and mention them.
3. Get the next version (read-only), with `.venv\Scripts\python.exe` when `.venv` exists:
   ```powershell
   python <skill-dir>/scripts/sync_telemetry.py --dry-run
   ```
   Zero-pad to 4 digits (`v0063`, not `v63`).

## 2. Quality gate

1. If anything under `.agents/skills/` changed and `scripts/sync_skills.py` exists, run it and stage `.claude/skills` too.
2. Run the gate defined in `git_workflow.md`. Without one, run what the project has: the checks in its CI workflow, its tests and linter, and the `manuscript-qa` validator when manuscript files changed.
3. Say which checks ran. Skip code checks when the commit touches only documentation or skills, and say so in the commit body.
4. If a check fails, fix it when the cause is in this change. Otherwise stop and report it; do not commit over a failure unless the user agrees.

## 3. Commit

1. Stage the intended files by path: `git add <paths>`.
2. Write the message in English:
   - Header: `v{N:04d} - <concise imperative summary>`
   - Body: bullets on what changed, why, and which checks ran.
   - Trailer: a `Co-Authored-By:` line for the agent and model that did the work. Never credit a different assistant.
3. Telemetry: `/update-documentation` refreshes the git log export. Do it with the commit only when the project rule asks, and never amend a pushed commit.
4. Confirm with `git log -1 --stat` and `git status --short`.

If a sandbox blocks `.git/index.lock` or the push, request the permission your tool offers and repeat the same command. Do not delete the lock while another git process runs.

## 4. Push (after every commit)

1. Push right after each successful commit, without asking the user again. A commit is not finished until it reaches the remote, so a request to commit already includes the push.
2. Run `git push origin HEAD` for the current branch, then `git status -sb` to confirm the branch is no longer ahead of its remote.
3. If the push fails, report the exact error and stop. Do not force-push, reset, or rewrite the commit to get past the failure; the remote may hold work you have not seen.
4. Never force-push without explicit approval from the user in the current conversation.
5. When the project has a remote CI workflow, check the run for the new commit with `gh run list --commit <sha>` and report its result.

## Related Skills

- `manuscript-qa`: manuscript check before the commit.
- `update-documentation`: documentation and telemetry refresh.
