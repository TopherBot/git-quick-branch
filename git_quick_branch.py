#!/usr/bin/env python3
"""git-quick-branch: create a timestamped git branch instantly.

Usage:
  git-quick-branch [prefix]
  git-quick-branch --help

If no prefix is supplied, "feature" is used.
"""
import subprocess as sp
import sys
from datetime import datetime

def run_git(args):
    """Run a git command, raise on error."""
    result = sp.run(["git"] + args, capture_output=True, text=True)
    if result.returncode != 0:
        print(result.stderr.strip(), file=sys.stderr)
        sys.exit(result.returncode)
    return result.stdout.strip()

def main():
    if "--help" in sys.argv or "-h" in sys.argv:
        print(__doc__)
        sys.exit(0)

    prefix = sys.argv[1] if len(sys.argv) > 1 else "feature"
    timestamp = datetime.now().strftime("%Y-%m-%d-%H%M")
    branch_name = f"{prefix}/{timestamp}"

    # Create and checkout the new branch
    run_git(["checkout", "-b", branch_name])
    print(f"Created new branch: {branch_name}")

if __name__ == "__main__":
    main()
