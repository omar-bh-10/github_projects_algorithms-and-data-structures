# 🧮 Algorithms & Data Structures

> A comprehensive, well-tested collection of classic algorithms and data structures implemented in **Python** and **C++**, each annotated with **time & space complexity** analysis.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![C++](https://img.shields.io/badge/C%2B%2B-17-00599C?logo=cplusplus&logoColor=white)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

---

## ✨ What's Inside

### 🔀 Sorting (`python/sorting`, `cpp/`)
Bubble, Insertion, Merge, Quick, Heap sort — with stability & complexity notes.

### 🕸️ Graph Algorithms (`python/graphs`)
BFS, DFS, Dijkstra's shortest path, and A* search.

### 🧩 Dynamic Programming (`python/dynamic_programming`)
Fibonacci, Longest Common Subsequence, 0/1 Knapsack, Coin Change, Edit Distance.

### 🏗️ Data Structures (`python/data_structures`)
Stack, Queue, Binary Search Tree, Union-Find (with path compression + union by rank).

---

## 🗂️ Structure

```
algorithms-and-data-structures/
├── python/
│   ├── sorting/sorts.py
│   ├── graphs/graph_algorithms.py
│   ├── dynamic_programming/dp.py
│   └── data_structures/structures.py
├── cpp/sorting.cpp
├── docs/complexity_analysis.md   # full Big-O reference table
└── tests/test_algorithms.py      # property-based & unit tests
```

---

## 🚀 Usage

### Python

```python
from python.sorting.sorts import quick_sort
from python.graphs.graph_algorithms import dijkstra

print(quick_sort([5, 2, 9, 1]))           # [1, 2, 5, 9]

graph = {"a": [("b", 1), ("c", 4)], "b": [("c", 2)], "c": []}
print(dijkstra(graph, "a"))                # {'a': 0, 'b': 1, 'c': 3}
```

### C++

```bash
g++ -std=c++17 -O2 cpp/sorting.cpp -o sorting && ./sorting
```

---

## 🧪 Testing

The Python suite includes **randomized property tests** that compare every sort
against Python's built-in `sorted()` across many random inputs:

```bash
pytest tests/ -v
```

CI (GitHub Actions) runs the Python tests **and** compiles + runs the C++ self-tests on every push.

---

## 📚 Complexity Reference

See [`docs/complexity_analysis.md`](docs/complexity_analysis.md) for a complete
Big-O table covering time, space, and stability of every implementation.

## 📜 License

MIT — see [LICENSE](LICENSE).
