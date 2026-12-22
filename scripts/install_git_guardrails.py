"""Install workspace global Git guardrails (anonymous noreply email, secret block, protected main)."""

from __future__ import annotations

import argparse
import os
import stat
import subprocess
from pathlib import Path

PRE_COMMIT_HOOK = """#!/bin/sh
# Prevent non-anonymous commits and accidental secret/credential file commits
email=$(git config user.email)
case "$email" in
  *@users.noreply.github.com) ;;
  *)
    echo "[pre-commit blocked] user.email ($email) must be a *@users.noreply.github.com address."
    exit 1
    ;;
esac

# Check staged filenames for sensitive files (preserve spaces in paths)
git diff --cached --name-only | while IFS= read -r f; do
  case "$f" in
    .env|.env.*|*.pem|*.key|*.p12|*.pfx|*id_rsa*|*id_ed25519*|*settings.local.json)
      echo "[pre-commit blocked] Sensitive file staged: $f"
      exit 1
      ;;
  esac
done || exit 1
exit 0
"""

PRE_PUSH_HOOK = """#!/bin/sh
# Block direct pushes to main; require pre-commit branch + PR Squash Merge
while read local_ref local_sha remote_ref remote_sha; do
  if [ "$remote_ref" = "refs/heads/main" ]; then
    echo "[pre-push blocked] Direct push to 'main' is disabled."
    echo "Please push to 'pre-commit' and merge via GitHub PR (Squash & Merge)."
    exit 1
  fi
done
exit 0
"""


def install_guardrails(repo_path: Path, user_name: str | None, user_email: str | None) -> None:
    git_dir = repo_path / ".git"
    if not git_dir.exists():
        raise SystemExit(f"Not a git repository: {repo_path}")

    if user_name:
        subprocess.run(["git", "-C", str(repo_path), "config", "user.name", user_name], check=True)
    if user_email:
        if not user_email.endswith("@users.noreply.github.com"):
            raise SystemExit(f"user.email must end with @users.noreply.github.com, got: {user_email}")
        subprocess.run(["git", "-C", str(repo_path), "config", "user.email", user_email], check=True)

    hooks_dir = git_dir / "hooks"
    hooks_dir.mkdir(parents=True, exist_ok=True)
    for name, content in (("pre-commit", PRE_COMMIT_HOOK), ("pre-push", PRE_PUSH_HOOK)):
        hook_file = hooks_dir / name
        hook_file.write_bytes(content.encode("utf-8"))  # Always LF
        mode = os.stat(hook_file).st_mode
        os.chmod(hook_file, mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        print(f"Installed hook: {hook_file}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Install workspace Git guardrails into a repository.")
    parser.add_argument("--repo", type=str, default=".", help="Path to target git repository.")
    parser.add_argument("--name", type=str, default=None, help="Git user.name to configure locally.")
    parser.add_argument("--email", type=str, default=None, help="Anonymous *@users.noreply.github.com email.")
    args = parser.parse_args()
    install_guardrails(Path(args.repo).resolve(), args.name, args.email)


if __name__ == "__main__":
    main()
