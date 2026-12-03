#!/usr/bin/env -S uv run --script
#MISE description="Print the working-docs folder for the current repo and branch"
#MISE alias="wd"
#MISE quiet=true
#MISE dir="{{cwd}}"
# /// script
# requires-python = ">=3.9"
# ///
"""Print the working-docs folder for the current repo and branch.

The folder is $WORKING_DOCS_DIR/<repo>/<branch>. The repo name comes from the
origin remote, or from the repo's top-level folder when there is no origin.
Prints the path only; does not create it.

Usage:
    mise run wd
"""

import os
import subprocess
from pathlib import Path


def git(*args):
    result = subprocess.run(["git", *args], capture_output=True, text=True)
    return result.stdout.strip() if result.returncode == 0 else ""


remote = git("remote", "get-url", "origin")
if remote:
    repo = Path(remote).name.removesuffix(".git")
else:
    repo = Path(git("rev-parse", "--show-toplevel")).name
branch = git("branch", "--show-current")
print(Path(os.environ["WORKING_DOCS_DIR"]) / repo / branch)
