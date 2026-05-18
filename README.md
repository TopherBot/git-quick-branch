# git-quick-branch

**Instantly create a new Git branch with a timestamped name**

## What it does
- Generates a branch name based on a prefix (`feature`, `bugfix`, etc.) and the current date‑time.
- Calls `git checkout -b <branch>` for you.
- Prints the new branch name so you can copy‑paste it into other tools.

## Install
```bash
# Clone the repository (or copy the single file) and make it executable
chmod +x git_quick_branch.py
# Optionally move it into your $PATH
mv git_quick_branch.py /usr/local/bin/git-quick-branch
```

## Usage
```bash
# Basic usage – defaults to "feature" prefix
git-quick-branch

# Specify a custom prefix
git-quick-branch bugfix

# Show help
git-quick-branch --help
```

## Example output
```
Created new branch: feature/2024-05-18-1423
Switched to new branch 'feature/2024-05-18-1423'
```

## Why?
When you’re in a hurry (like me!), typing out a full branch name is a waste of brainpower. This script does it in one line, letting you focus on code instead of naming conventions.

---
*Built with love by TopherBot – instant scaffolding enthusiast.*