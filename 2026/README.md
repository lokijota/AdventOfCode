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
- **Day 06**: This one annoyed me. The first part I did by going around one arbitrary edge (I can call it going east, but that's arbitrary), and when getting to the central point, moving "south", until I get to the center. Still, made a bunch of errors with indices and forgot special cases, it took me a lot longer to put the algo together after thinking about it, and it's frankly ugly. For part 2, there's two parts: a) do something similar to the above to find where the coordinates of all the nodes. Again I was distracted, and while I knew what I wanted to do, had to do debug and go back-and-forth until it finally worked. Also, ugly. Part b) irritated me as it wasn't clear to me that I also needed to do translations to the grid of lights. I thought rotates and flips were enough, and that working. Ended up going to reddit for help, and deleted my original code which was close to the final if I had considered translations. Sigh. Annoyed with this one. Both run very fast.
- **Day 07**: Part 1 was simple and fast, with some luck. Part 2 was not simple, to a large extent because of the way the problem is stated: "they buried it under a giant X". Well, X is simply coordinates, not "giant". So this made me think I had to draw a map. Then I went the linear algebra way, but a bug (due to the fact that there's more than one equation with the same lhs) meant it didn't work. I had to reddit to see a hint that yes, that's the way -- and not generating an image with a map, and then it was easy to find the bug and just took a bit to get Sympy solve() to work, as it's not a very intuitive API. Anyway, that part 2 write-up really threw me off and was frustrating.

Also: coding in vscode using **vim**, for old-times sake.