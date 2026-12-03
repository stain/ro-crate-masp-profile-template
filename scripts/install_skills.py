"""Install the RO-Crate agent skills into .agents/skills/, where GitHub Copilot
(cloud agent, CLI, VS Code), Codex and other agents find them.

The skills come from https://github.com/stain/ro-crate-skills (Apache-2.0),
pinned to one commit. To update: set SKILLS_COMMIT to a newer commit, run
`python scripts/install_skills.py`, review the diff, and update the commit in
NOTICE.

Needs GitHub CLI 2.90.0 or later (`gh skill` is in public preview), logged in
with `gh auth login`: it fetches each file through the GitHub API, and the 60
requests an hour allowed without login are not enough for all skills.
"""
import subprocess
import sys
from pathlib import Path

SKILLS_REPO = "stain/ro-crate-skills"
SKILLS_COMMIT = "05219a20c5d206c89952ddbce09fb748fd1d5af2"

root = Path(__file__).resolve().parent.parent
sys.exit(subprocess.run(
    ["gh", "skill", "install", SKILLS_REPO, "--all", "--pin", SKILLS_COMMIT,
     "--dir", ".agents/skills", "--force"],
    cwd=root,
).returncode)
