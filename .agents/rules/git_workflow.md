# Rule: Git & Telemetry Workflow

- **Commit Naming:** Use sequential 4-digit version prefixes `v0001 - <summary>` (`v{N:04d} - <summary>`).
- **Verbose Commit Bodies:** Include clear bullet points summarizing *what* changed, *why*, and what QA checks passed.
- **Pre-Commit QA Gate:** Run `.agents/skills/manuscript-qa/scripts/validate_manuscript.py --strict` before committing any changes under `docs/manuscript/`.
- **Telemetry:** `/update-documentation` runs `scripts/github_logger.py` to refresh `docs/telemetry/`. Commit does not regenerate it and never amends a pushed commit.
- **Push:** push right after every commit, without asking again: a request to commit includes the push. Never force-push without explicit approval.
