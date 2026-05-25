# 8-Puzzle Solver

A clean, well-documented Python implementation of the classic 8-puzzle solver. This project provides a command-line solver using informed search (A*), with support for common heuristics and easy-to-run examples.

**Highlights:**
- Implements A* search for the 8-puzzle sliding-tile problem
- Heuristics: Manhattan distance and Misplaced Tiles
- Simple CLI usage and example puzzles
- Well-documented code and instructions for running and pushing to GitHub

**Language:** Python 3.8+

Project contents
- `eight_puzzle.py` — main solver implementation and CLI entrypoint.

Usage

1. Install Python 3.8+ (if not installed).
2. Run the solver from the project root:

```bash
python eight_puzzle.py
```

The script will prompt for input or demonstrate example initial states depending on how it's implemented.

Recommended options
- Manhattan distance heuristic (recommended for efficiency)
- Trace a single solution to inspect the move sequence and depth

Algorithm and heuristics

This project uses A* search to find the shortest path from a scrambled state to the solved state. A* combines the path cost `g(n)` and a heuristic estimate `h(n)` to prioritize nodes. Two common heuristics are provided:

- Misplaced Tiles: counts tiles not in their goal position (admissible, but weaker)
- Manhattan Distance: sum of Manhattan distances for each tile to its goal (stronger, usually faster)

File structure
- `eight_puzzle.py` — solver and CLI.

Testing and examples

Add or modify example initial states inside `eight_puzzle.py` to verify solver performance. For quick manual checks, use known solvable states with small solution depths (2–20 moves) and a few harder ones to stress-test A*.

How to push this project to your GitHub repository

Run these commands from the project root. Replace the remote URL if you prefer SSH.

```bash
# add remote if not already present
git remote add origin https://github.com/Eng-Yahia/8-puzzle.git
# ensure main branch
git branch -M main
git add .
git commit -m "Add 8-puzzle solver and README"
git push -u origin main
```

Notes on authentication
- For HTTPS pushes, GitHub now requires a personal access token (PAT) instead of your account password. Use `gh auth login` (GitHub CLI) or configure a PAT as your credential helper.

Contributing

Contributions are welcome. Consider opening issues for feature requests or performance problems. Suggested improvements:
- Add more search algorithms (IDA*, BFS, bidirectional search)
- Add unit tests and benchmarking harness
- Provide a graphical UI or web frontend

License

This project is provided without a license by default. Add a `LICENSE` file if you wish to make the project open-source (MIT, Apache-2.0, etc.).

Author

Eng-Yahia — repository: https://github.com/Eng-Yahia/8-puzzle.git
