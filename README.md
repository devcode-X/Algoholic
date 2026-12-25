# Algoholic

Run `python algorithms.py` to trace a binary search and exercise shortest paths in a cyclic graph. No packages are required.

- **Binary search** accepts a sorted sequence and yields inclusive boundaries, midpoint and a comparison at each step. A comparison of zero means the target was found. Time grows as O(log n).
- **Breadth-first search** accepts an adjacency map and reconstructs a shortest unweighted path. It visits each reachable vertex once and runs in O(V + E).

The original HackSprint concept also described a practice dashboard and visual editor. The implementation here is a small Python library. The executable examples double as regression checks.
