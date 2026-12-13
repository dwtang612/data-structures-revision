# Tooling: uv, git, tests, and what the errors mean

For `help()`, `pydoc`, the debugger and `timeit`, see
[../docs/python-tools.md](../docs/python-tools.md). This note covers the
project-level tools.

---

## uv

uv manages Python versions, virtual environments and packages for a project.

| Command | What it does |
|---|---|
| `uv init` | start a project (creates `pyproject.toml`) |
| `uv add numpy` | add a dependency, install it, update the lock file |
| `uv add --dev pytest` | add a tool only needed while developing |
| `uv sync` | make `.venv` match `pyproject.toml` and `uv.lock` exactly |
| `uv run python file.py` | run inside the project's environment, no activation needed |
| `uv run --offline pytest` | same, without checking the internet |
| `uvx ruff check .` | run a tool without adding it to the project |

**The files:**
- `pyproject.toml`: what the project needs, written by you (and `uv add`).
- `uv.lock`: the exact versions that were installed. Commit it, so the project installs the same way everywhere.
- `.venv/`: the installed packages. **Never commit it** (it's in `.gitignore`), and it's rebuilt from the other two.

**`package = false`** (under `[tool.uv]`): tells uv this is a set of scripts,
not an installable library, so it won't look for a `src/` package to build.
That fixed "Expected a Python module at src/..." in MNIST.

**A virtual environment isn't portable.** The launch scripts inside `.venv`
hard-code the folder's full path. Move or rename the project and they break
("Failed to spawn: pytest, No such file or directory"). Fix: `rm -rf .venv` then
`uv sync`.

**"VIRTUAL_ENV does not match the project environment path":** an old
environment is still activated in your shell. Harmless; uv ignores it. Run
`deactivate` or open a new terminal. With uv you never need to activate anything.

---

## git

**The everyday loop:**

```bash
git status                    # what changed?
git add file1.py file2.py     # stage specific files
git commit -m "Say why"       # save a snapshot locally
git push                      # send commits to GitHub
```

Commits are local, so you can commit with no internet and push later.

**Starting a new repo:**

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/USER/REPO.git
git push -u origin main       # -u remembers the remote, so later just: git push
```

Create the empty repo on GitHub **first**, with no README or license, or the two
histories won't match.

**What the errors mean:**

| Error | Meaning | Fix |
|---|---|---|
| `fatal: not a git repository` | you're not inside the project folder | `cd` into it; `pwd` shows where you are |
| `ERROR: Repository not found` | the GitHub repo doesn't exist, or the name doesn't match | create it, or check `git remote -v` |
| a commit line showing `[mainDirectory ...]` | your default branch name setting is unusual | `git config --global init.defaultBranch main` |
| `rejected ... fetch first` | GitHub has commits you don't (e.g. you added a file on the website) | `git pull`, then push |

**Branches:** for solo learning projects, committing to `main` is fine. Branches
matter when several people work at once, or when you want to try a risky
experiment you might throw away.

---

## pytest vs unittest

My OMSCS course test files use **unittest**, the testing tool built into Python.
This repo uses **pytest**. They do the same job.

```python
# unittest style
import unittest

class TestStack(unittest.TestCase):
    def test_pop(self):
        self.assertEqual(stack.pop(), 3)
        with self.assertRaises(IndexError):
            empty.pop()

# pytest style
import pytest

def test_pop():
    assert stack.pop() == 3
    with pytest.raises(IndexError):
        empty.pop()
```

pytest uses plain `assert` and plain functions, and it can also run unittest
files unchanged. That's why most Python projects use it.

`@pytest.mark.parametrize` runs one test with many inputs. Each input shows up as
its own pass or fail, like `test_is_balanced[((-False]`.

**Reading a failure:** start at the bottom of the output. The `E` lines show the
error, and pytest prints the actual values that were compared.

---

## Ruff

Linter (finds problems) and formatter (fixes layout) in one tool.

- `I001: Import block is un-sorted`: imports aren't grouped and sorted.
- `F841: Local variable is assigned to but never used`: rename it `_` if you meant to ignore it.
- `F401: imported but unused`: delete the import.

In VS Code with the Ruff extension: set Ruff as the default Python formatter,
turn on "Format On Save", and add "Organize Imports" as a code action on save if
you want imports sorted automatically.
