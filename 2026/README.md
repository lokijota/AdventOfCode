# Advent Of Code 2026

Coding in Python 3.15.1. Again usign uv (https://docs.astral.sh/uv/) as a package manager. No AI used (what would be the point?)

# uv

Setup steps:

- Installed as per guidance on `uv` docs.
- Created a folder for AOC 2026 and cd'd into it
- `uv init --python 3.15` to create the project in the current
- Updated the contents of `pyproject.toml` (e.g., add the part about `package = false`)
- Remove the src folder
- `source .venv/bin/activate` to activate the environment (needed before running the code)
- `uv add numpy`, etc. to add python packages
- If there is an error with Vs Code not using the right Python environment, do: View > Command Pallete > Python: Select Interpreter.

(add several small issues with this, for some reason, *sigh*)

# Notes on the execises

- **Day 01**: Simple, solvable just with dictionaries/list/mult.
- **Day 02**: Simple and fast. Not elegant solutions, but work and are fast.
- **Day 03**: Part 1 was simple, more about picking a data structure. Part 2 was more complicated with the rotation arithmetic.
- **Day 04**: Took me some time thinking about it, until I realized is was simply splitting in blocks of different sizes and matching them.
- **Day 05**: Really happy with this one. It runs very fast, too. I almost went into generating lists of commands to execute (buttons to press), then just defined lambdas and apply them to the entire list of previously obtained numbers. Felt very good to solve this one! Thinking pays off.


Also: coding in vscode using **vim**, for old-times sake.