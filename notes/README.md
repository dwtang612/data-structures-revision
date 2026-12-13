# Notes

Plain-English notes on the Python I've been writing: the MNIST project, my
OMSCS coursework, and this repo. The goal is to understand *why* the code works,
not just that it does.

| Note | What it covers |
|---|---|
| [01-python-language.md](01-python-language.md) | The language features that keep showing up: modules, classes, generators, `lambda` and `key=`, dicts, `float("inf")`, copying, exceptions, and the traps |
| [02-numpy.md](02-numpy.md) | Arrays, shapes, dtypes, vectorization, broadcasting, axes, and the dtype bugs that bite in computer vision |
| [03-mnist-walkthrough.md](03-mnist-walkthrough.md) | Everything the `mnist-from-scratch` project taught, file by file, including the bugs |
| [04-tooling.md](04-tooling.md) | uv, git, pytest vs unittest, and what the common error messages actually mean |
| [05-algorithms-course-to-python.md](05-algorithms-course-to-python.md) | How CS 6515 Graduate Algorithms pseudocode maps to Python and to this repo, plus stretch exercises |

## A rule for this folder

This repo is public. Georgia Tech's honor code doesn't allow posting assignment
code or solutions, so these notes only explain general concepts and Python
patterns, using fresh examples. Course-specific material stays in the private
`schoolwork` folder.

## How to use them

Read a note, then open a Python shell (`uv run python`) and type the examples
yourself. Change them and see what breaks. Reading code teaches you less than
running it.
